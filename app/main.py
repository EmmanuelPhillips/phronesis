import time
import os
from uuid import uuid4

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from phronesis.models import Attempt
from phronesis.repository import (
    create_learner,
    delete_learner_data,
    get_learner,
    get_learner_mastery,
    record_attempt,
)
from phronesis.seed import seed_database
from phronesis.learner_service import update_learner_mastery
from phronesis.task_selector import select_next_task
from phronesis.evaluation import evaluate_task
from phronesis.repository import get_all_skills
from phronesis.knowledge_tracing import BKTParameters

from phronesis.generation_service import TaskGenerationService


# --------------------------------------------------
# Application setup
# --------------------------------------------------

st.set_page_config(
    page_title="Phronesis",
    page_icon="🧠",
    layout="centered",
)

try:
    demo_mode_setting = st.secrets.get("PHRONESIS_DEMO_MODE", None)
except st.errors.StreamlitSecretNotFoundError:
    demo_mode_setting = None

if demo_mode_setting is None:
    demo_mode_setting = os.getenv("PHRONESIS_DEMO_MODE", "false")

DEMO_MODE = str(demo_mode_setting).lower() == "true"

seed_database()

if "learner_id" not in st.session_state:
    st.session_state.learner_id = f"learner-{uuid4()}"

LEARNER_ID = st.session_state.learner_id

learner = get_learner(LEARNER_ID)

if learner is None:
    learner = create_learner(
        "Local learner",
        learner_id=LEARNER_ID,
    )

if "data_deleted_message" in st.session_state:
    st.success(st.session_state.data_deleted_message)
    del st.session_state.data_deleted_message

# --------------------------------------------------
# AI exercise generation
# --------------------------------------------------

if not DEMO_MODE:
    with st.sidebar:
        st.header("Generate exercises")

        skills = get_all_skills()

        if not skills:
            st.warning("No skills are currently available.")

        else:
            skill_names = {
                skill.name: skill.id
                for skill in skills
            }

            topic = st.text_input(
                "Exercise topic",
                placeholder="e.g. Python loops",
            )

            selected_skill = st.selectbox(
                "Target skill",
                options=list(skill_names.keys()),
            )

            difficulty = st.selectbox(
                "Difficulty",
                options=[1, 2, 3],
            )

            count = st.number_input(
                "Number of exercises",
                min_value=1,
                max_value=5,
                value=1,
            )

            if st.button("Generate exercises"):
                if not topic.strip():
                    st.warning("Please enter a topic.")

                else:
                    try:
                        with st.spinner(
                            "Generating and verifying exercises..."
                        ):
                            service = TaskGenerationService()

                            generated_tasks = service.generate_and_save(
                                topic=topic.strip(),
                                skill_ids=[skill_names[selected_skill]],
                                valid_skill_ids=set(skill_names.values()),
                                difficulty=difficulty,
                                count=count,
                            )

                        st.success(
                            f"Successfully generated "
                            f"{len(generated_tasks)} exercises!"
                        )

                    except Exception as error:
                        st.error(
                            f"Exercise generation failed: {error}"
                        )

# --------------------------------------------------
# Privacy and data deletion
# --------------------------------------------------

if "confirm_delete_data" not in st.session_state:
    st.session_state.confirm_delete_data = False

with st.sidebar:
    st.divider()
    st.subheader("Privacy")

    if not st.session_state.confirm_delete_data:
        if st.button("Delete my data"):
            st.session_state.confirm_delete_data = True
            st.rerun()

    else:
        st.warning(
            "This will permanently delete your learning history "
            "and mastery progress. Shared exercises will remain."
        )

        confirm_col, cancel_col = st.columns(2)

        with confirm_col:
            if st.button("Confirm deletion", type="primary"):
                deleted = delete_learner_data(LEARNER_ID)

                # Start a fresh learner session.
                st.session_state.learner_id = f"learner-{uuid4()}"

                # Reset the current exercise and related state.
                st.session_state.current_task_id = None
                st.session_state.start_time = time.time()
                st.session_state.hint_index = 0
                st.session_state.hints_used = 0
                st.session_state.last_result = None
                st.session_state.confirm_delete_data = False

                st.session_state.data_deleted_message = (
                    "Your learning data has been deleted."
                    if deleted
                    else "No saved learning data was found."
                )

                st.rerun()

        with cancel_col:
            if st.button("Cancel"):
                st.session_state.confirm_delete_data = False
                st.rerun()

# --------------------------------------------------
# Session state
# --------------------------------------------------

if "current_task_id" not in st.session_state:
    st.session_state.current_task_id = None

if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()

if "hint_index" not in st.session_state:
    st.session_state.hint_index = 0

if "hints_used" not in st.session_state:
    st.session_state.hints_used = 0

if "last_result" not in st.session_state:
    st.session_state.last_result = None


# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("Phronesis")
st.caption("Adaptive programming practice")

st.write(
    f"Welcome, {learner.name}."
)

st.markdown("""
Phronesis is an adaptive programming practice platform
designed to strengthen your understanding of code through
short, targeted exercises.

Rather than simply providing solutions, Phronesis encourages
you to reason about how code works, predict its behaviour,
and develop your programming knowledge over time.
""")

with st.expander("How does it work?"):
    st.markdown("""
    1. **Attempt an exercise:** Read the Python code and
       predict its output or provide the requested answer.

    2. **Use hints:** If you're stuck, reveal hints to help
       guide your reasoning.

    3. **Receive feedback:** Submit your answer to see
       whether it is correct and understand the expected result.

    4. **Build mastery:** Your performance influences your
       estimated understanding of different programming skills.

    5. **Adapt your practice:** Future exercises are selected
       based on your estimated skill mastery.
    """)

st.divider()

# --------------------------------------------------
# Learner progress
# --------------------------------------------------

st.subheader("Your progress")

skills = get_all_skills()
mastery_records = get_learner_mastery(LEARNER_ID)

mastery_by_skill = {
    record.skill_id: record.probability_known
    for record in mastery_records
}

if not mastery_records:
    st.info(
        "Complete some exercises to start building "
        "your skill mastery."
    )

else:
    for skill in skills:
        probability = mastery_by_skill.get(
            skill.id,
            BKTParameters().initial_mastery,
        )

        st.write(f"**{skill.name}**")

        st.progress(probability)

        st.caption(
            f"Estimated mastery: {probability:.1%}"
        )

st.divider()

# --------------------------------------------------
# Previous attempt feedback
# --------------------------------------------------
if st.session_state.last_result is not None:
    result = st.session_state.last_result

    if result["correct"]:
        st.success(result["feedback"])
    else:
        st.error(result["feedback"])
        st.write(
            f"Expected answer: {result['expected_answer']}"
        )

    st.subheader("Updated skill mastery")

    for skill_id, probability in result["mastery"].items():
        st.write(f"**{skill_id}:** {probability:.1%}")

    st.divider()


# --------------------------------------------------
# Adaptive task selection
# --------------------------------------------------

task = select_next_task(LEARNER_ID)

if task is None:
    st.warning("There are currently no available tasks.")
    st.stop()


# --------------------------------------------------
# Reset task-specific state when task changes
# --------------------------------------------------

if st.session_state.current_task_id != task.id:
    st.session_state.current_task_id = task.id
    st.session_state.start_time = time.time()
    st.session_state.hint_index = 0
    st.session_state.hints_used = 0


# --------------------------------------------------
# Task display
# --------------------------------------------------

st.subheader(task.title)

st.write(task.description)

st.caption(
    f"Difficulty: {task.difficulty}/3"
)

st.code(task.code, language="python")


# --------------------------------------------------
# Hints
# --------------------------------------------------

if task.hints:
    st.subheader("Hints")

    # Display previously revealed hints.
    for index, hint in enumerate(
        task.hints[:st.session_state.hint_index],
        start=1,
    ):
        st.info(f"Hint {index}: {hint}")

    # Reveal the next hint.
    if st.session_state.hint_index < len(task.hints):
        if st.button("Show hint"):
            st.session_state.hint_index += 1
            st.session_state.hints_used += 1
            st.rerun()


# --------------------------------------------------
# Answer submission
# --------------------------------------------------

with st.form("answer_form"):
    submitted_answer = st.text_area(
    "Your answer",
    key=f"answer_{task.id}"
)

    submitted = st.form_submit_button("Submit answer")

    if submitted:
        if not submitted_answer.strip():
            st.warning("Please enter an answer.")
        else:
            evaluation_result = evaluate_task(
            task,
            submitted_answer,
            )

            is_correct = evaluation_result.is_correct

            duration = time.time() - st.session_state.start_time

            attempt = Attempt(
                id=str(uuid4()),
                learner_id=LEARNER_ID,
                task_id=task.id,
                submitted_answer=submitted_answer,
                is_correct=is_correct,
                hints_used=st.session_state.hints_used,
                duration_seconds=duration,
            )

            # Record the completed attempt.
            record_attempt(attempt)

            # Update mastery for the skills associated
            # with the completed task.
            updated_mastery = update_learner_mastery(
                attempt,
                task.skill_ids,
            )

            # Save feedback for the next Streamlit rerun.
            st.session_state.last_result = {
                "correct": is_correct,
                "feedback": evaluation_result.feedback,
                "task_title": task.title,
                "expected_answer": evaluation_result.expected_answer,
                "mastery": {
                    record.skill_id: record.probability_known
                    for record in updated_mastery
                },
            }

            # Reset exercise-specific state.
            st.session_state.hint_index = 0
            st.session_state.hints_used = 0
            st.session_state.start_time = time.time()

            st.rerun()
