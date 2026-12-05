import streamlit as st

from optimizer import OptimizerError, optimize_bullet

st.set_page_config(page_title="Resume Bullet Optimizer", page_icon="\U0001F4DD")
st.title("Resume Bullet Point Optimizer")
st.caption("Rewrites a resume bullet to be more impactful, keeping your facts and never inventing numbers.")

bullet_point = st.text_area("Enter your resume bullet point:")

if st.button("Optimize"):
    if not bullet_point.strip():
        st.warning("Please enter a bullet point to optimize.")
    else:
        try:
            with st.spinner("Working..."):
                optimized_bullet = optimize_bullet(bullet_point)
        except OptimizerError as error:
            st.error(str(error))
        else:
            st.success("Optimized bullet point:")
            st.write(optimized_bullet)
