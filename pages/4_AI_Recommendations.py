import streamlit as st

from modules.recommendations import generate_recommendations

st.title("🤖 AI Recommendations")

if "dataset" not in st.session_state:
    st.warning("Please upload a dataset first.")
    st.stop()

df = st.session_state["dataset"]

recommendations = generate_recommendations(df)

if recommendations.empty:
    st.success("🎉 Excellent! No recommendations needed.")
else:

    st.success(f"Found {len(recommendations)} recommendation(s)")

    st.markdown("---")

    for i, row in recommendations.iterrows():

        with st.container(border=True):

            st.subheader(f"🤖 Recommendation #{i+1}")

            col1, col2 = st.columns(2)

            with col1:
                st.write(f"**📌 Column:** {row['Column']}")
                st.write(f"**⚠️ Issue:** {row['Issue']}")

            with col2:
                st.write(f"**✅ Recommendation:** {row['Recommendation']}")
                st.write(f"**🎯 Confidence:** {row['Confidence']}")

            st.write("**📖 Reason**")
            st.info(row["Reason"])

        st.write("")