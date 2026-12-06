
import ollama
import json
import re
import time

from tools import calculate_average, get_college_fees
from guardrails import validate_marks


MODEL = "qwen2.5:1.5b"


# ==========================================
# 1. TOOL SELECTION PROMPT
# ==========================================

SYSTEM_PROMPT = """
You select tools for a college assistant.

Available tools:

get_college_fees:
Retrieve sample course fees.

calculate_average:
Calculate numerical academic marks.

none:
No tool is required.

Rules:

- Never invent course names or marks.
- Never remove invalid marks.
- If information is missing, select none.
- Do not answer the question yourself.
- Return only JSON.

Examples:

Question: What are MBA fees?
{"tool": "get_college_fees", "course": "mba"}

Question: What are Java course fees?
{"tool": "get_college_fees", "course": "java"}

Question: fees
{"tool": "none"}

Question: Calculate average of 80, 90, 70
{"tool": "calculate_average", "marks": [80, 90, 70]}

Question: Calculate average of -10, 200, 500
{"tool": "calculate_average", "marks": [-10, 200, 500]}

Question: Calculate average of 90, 80 and apple
{"tool": "none"}

Question: Calculate my average
{"tool": "none"}

Question: What is Python?
{"tool": "none"}

Question: My name is Avila
{"tool": "none"}

Question: What is my name?
{"tool": "none"}
"""


# ==========================================
# 2. GENERAL ANSWER PROMPT
# ==========================================

ANSWER_PROMPT = """
You are a helpful college AI assistant.

- Answer general academic questions.
- Keep answers short and simple.
- Use conversation history when relevant.
- Prioritize the student's current question.
- Remember information provided by the student.
- Never invent personal information.
- Never invent college fees.
- Never independently calculate student marks.
- Ask for clarification when information is missing.
"""


# ==========================================
# 3. COLLEGE AI AGENT CLASS
# ==========================================

class CollegeAgent:

    def __init__(self):

        self.conversation_history = []

        self.general_history = []

        self.last_intent = "general"

        self.student_name = None

        self.total_llm_calls = 0

        self.allowed_tools = {
            "get_college_fees",
            "calculate_average",
            "none"
        }


    # ======================================
    # 4. PROCESS ONE STUDENT QUESTION
    # ======================================

    def run(self, question):

        start_time = time.perf_counter()

        question = question.strip()

        lower_question = question.lower()

        llm_calls = 0

        tool_name = None

        decision = None

        route = "Unknown"

        guardrail = "Not applicable"

        tool_result = "No tool was executed."

        error_message = None

        answer = ""


        try:

            # ==============================
            # 5. IDENTIFY REQUEST TYPE
            # ==============================

            fee_request = bool(
                re.search(
                    r"\b(fee|fees|cost|tuition|price)\b",
                    lower_question
                )
            )

            calculation_request = bool(
                re.search(
                    r"\b(average|avg)\b",
                    lower_question
                )
            )

            follow_up = lower_question.startswith(
                ("what about", "how about", "and ")
            )

            known_courses = {
                "ai",
                "mba",
                "computer science",
                "data science"
            }

            course_only = (
                lower_question.rstrip("?.!")
                in known_courses
            )

            if self.last_intent == "fees":

                if follow_up or course_only:

                    fee_request = True


            # ==============================
            # 6. STUDENT NAME MEMORY
            # ==============================

            name_match = re.fullmatch(
                r"my name is\s+(.+?)[.!]?",
                question,
                re.IGNORECASE
            )

            name_question = (
                lower_question.rstrip("?.!")
                in {
                    "what is my name",
                    "do you remember my name",
                    "what's my name"
                }
            )


            if not question:

                route = "Empty input"

                answer = "Please enter a question."


            elif name_match:

                route = "Name storage"

                self.student_name = (
                    name_match.group(1).strip()
                )

                answer = f"Hello, {self.student_name}!"

                self.last_intent = "general"


            elif name_question:

                route = "Name recall"

                if self.student_name:

                    answer = (
                        f"Your name is {self.student_name}."
                    )

                else:

                    answer = (
                        "You have not told me your name yet."
                    )

                self.last_intent = "general"


            # ==============================
            # 7. BUSINESS TOOL REQUEST
            # ==============================

            elif fee_request or calculation_request:

                route = "Business tool"

                routing_question = question

                if fee_request and not re.search(
                    r"\b(fee|fees|cost|tuition|price)\b",
                    lower_question
                ):

                    routing_question = (
                        f"Question about course fees: {question}"
                    )


                llm_calls += 1

                response = ollama.chat(
                    model=MODEL,
                    messages=[
                        {
                            "role": "system",
                            "content": SYSTEM_PROMPT
                        },
                        {
                            "role": "user",
                            "content": routing_question
                        }
                    ],
                    format="json",
                    options={"temperature": 0}
                )


                decision = json.loads(
                    response.message.content
                )

                if not isinstance(decision, dict):

                    raise ValueError("Invalid decision.")

                tool_name = decision.get("tool")

                if not isinstance(tool_name, str):

                    raise ValueError("Invalid tool name.")

                if tool_name not in self.allowed_tools:

                    raise ValueError("Unauthorized tool.")


                # ==========================
                # 8. COURSE FEE RETRIEVAL
                # ==========================

                if fee_request and not calculation_request:

                    self.last_intent = "fees"

                    course = decision.get("course")

                    if (
                        tool_name != "get_college_fees"
                        or not isinstance(course, str)
                        or not course.strip()
                    ):

                        answer = (
                            "Which course would you like "
                            "to know the fees for?"
                        )

                    else:

                        course = course.strip().lower()

                        if course not in lower_question:

                            guardrail = "Course validation failed."

                            answer = (
                                "Please specify the course name."
                            )

                        else:

                            result = get_college_fees(course)

                            tool_result = (
                                f"Sample course fees for "
                                f"{course}: {result}"
                            )

                            if result == "Course not found":

                                answer = (
                                    f"The {course.upper()} course "
                                    "fees are not available "
                                    "in the sample data."
                                )

                            else:

                                answer = (
                                    f"The sample {course.upper()} "
                                    f"course fees are {result}."
                                )


                # ==========================
                # 9. AVERAGE CALCULATION
                # ==========================

                elif calculation_request and not fee_request:

                    self.last_intent = "calculation"

                    if tool_name != "calculate_average":

                        answer = (
                            "Please provide valid numerical "
                            "marks between 0 and 100."
                        )

                    else:

                        marks = decision.get("marks")

                        is_valid, message = validate_marks(
                            marks
                        )

                        guardrail = message

                        if not is_valid:

                            tool_result = "Tool execution blocked."

                            answer = message

                        else:

                            result = calculate_average(marks)

                            tool_result = (
                                f"Average marks: {round(result, 2)}"
                            )

                            answer = (
                                f"Your average marks are "
                                f"{round(result, 2)}."
                            )

                else:

                    answer = (
                        "Please ask about fees and marks "
                        "in separate questions."
                    )


            # ==============================
            # 10. GENERAL ACADEMIC QUESTION
            # ==============================

            else:

                route = "General question"

                self.last_intent = "general"

                llm_calls += 1

                final_response = ollama.chat(
                    model=MODEL,
                    messages=[
                        {
                            "role": "system",
                            "content": ANSWER_PROMPT
                        },
                        *self.general_history[-6:],
                        {
                            "role": "user",
                            "content": question
                        }
                    ],
                    options={"temperature": 0}
                )

                answer = final_response.message.content

                self.general_history.append({
                    "role": "user",
                    "content": question
                })

                self.general_history.append({
                    "role": "assistant",
                    "content": answer
                })


        # ==================================
        # 11. ERROR HANDLING
        # ==================================

        except json.JSONDecodeError:

            error_message = "Invalid JSON response."

            answer = (
                "I could not process your request. "
                "Please try again."
            )


        except Exception as error:

            error_message = str(error)

            answer = (
                "Something went wrong. "
                "Please try again."
            )


        # ==================================
        # 12. UPDATE MEMORY
        # ==================================

        if question:

            self.conversation_history.append({
                "role": "user",
                "content": question
            })

            self.conversation_history.append({
                "role": "assistant",
                "content": answer
            })


        self.total_llm_calls += llm_calls

        execution_time = round(
            time.perf_counter() - start_time,
            2
        )


        # ==================================
        # 13. RETURN STRUCTURED RESPONSE
        # ==================================

        return {
            "answer": answer,
            "route": route,
            "tool": tool_name,
            "decision": decision,
            "tool_result": tool_result,
            "guardrail": guardrail,
            "llm_calls": llm_calls,
            "total_llm_calls": self.total_llm_calls,
            "memory_size": len(self.conversation_history),
            "last_intent": self.last_intent,
            "execution_time": execution_time,
            "error": error_message
        }
