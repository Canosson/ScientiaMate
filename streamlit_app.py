import streamlit as st
from html import escape

from agent import run_scientiamte


def display_report(report) -> None:
    st.subheader(f"Here are your results for '{report.topic}':")

    st.subheader("Summary")
    st.write(report.summary)

    st.subheader("Keywords")
    st.write(", ".join(report.keywords))

    st.subheader("Key Takeaways")
    for i, t in enumerate(report.key_takeaways, 1):
        st.write(f"{i}. {t}")

    st.subheader("Notable Authors")
    for a in report.notable_authors:
        st.write(f"- {a}")

    # st.subheader("Mind Map")
    display_mind_map(report.mind_map)
   
    st.subheader("Bibliography")
    for ref in report.bibliography:
        st.write(f"- {ref}")

    st.subheader("4-Week Learning Plan (7 hrs/week)")
    for i, week in enumerate(report.learning_plan, 1):
        st.markdown(f"**Week {i}:** {week}")

    st.subheader("Sources")
    for s in report.sources:
        st.markdown(f"- [{s.title}]({s.url})")

def display_mind_map(nodes) -> None:
    st.subheader("Mind Map")
    st.markdown(
        """
        <style>
        .mind-map {
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }
        .mind-node {
            border: 1px solid #d0d7de;
            border-radius: 8px;
            padding: 0.85rem;
            background: None ;
        }
        .mind-concept {
            display: inline-block;
            border-radius: 999px;
            padding: 0.4rem 0.75rem;
            background: #1f6feb;
            color: white;
            font-weight: 600;
            margin-bottom: 0.6rem;
        }
        .mind-children {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
        }
        .mind-child {
            display: inline-flex !important;
            align-items: center !important;
            border-radius: 999px !important;
            padding: 0.38rem 0.7rem !important;
            background-color: #34d399 !important;
            color: #ffffff !important;
            border: 1px solid #10b981 !important;
            font-size: 0.9rem !important;
            line-height: 1.2 !important;
            font-weight: 600 !important;
        }
        .mind-child::before {
            content: "";
            width: 0.35rem;
            height: 0.35rem;
            border-radius: 999px;
            background: #047857;
            margin-right: 0.45rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    html = ['<div class="mind-map">']
    for node in nodes:
        concept = escape(node.concept)
        html.append('<div class="mind-node">')
        html.append(f'<div class="mind-concept">{concept}</div>')
        html.append('<div class="mind-children">')
        for child in node.children:
            child_text = escape(child)
            html.append(f'<span class="mind-child">{child_text}</span>')
        html.append("</div></div>")
    html.append("</div>")

    st.markdown("".join(html), unsafe_allow_html=True)


def main() -> None:
    st.set_page_config(page_title="ScientiaMate", page_icon="SM", layout="wide")
    st.title("ScientiaMate")
    st.caption("Research a topic and generate a structured study report.")

    with st.form("research_topic_form"):
        topic_col, submit_col = st.columns([4, 1])
        with topic_col:
            topic = st.text_input(
                "Insert your topic in the box below:",
                placeholder="e.g., Reinforcement learning in robotics",
            )
        with submit_col:
            st.write("")
            st.write("")
            submitted = st.form_submit_button("Research this topic")

    if submitted:
        clean_topic = topic.strip()
        if not clean_topic:
            st.warning("Enter a research topic before submitting.")
            return

        with st.spinner("Researching topic..."):
            try:
                report = run_scientiamte(clean_topic)
            except Exception as exc:
                st.error(f"Research failed: {exc}")
                return

        display_report(report)


if __name__ == "__main__":
    main()
