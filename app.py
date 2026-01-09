import streamlit as st
from streamlit_option_menu import option_menu
import requests
from streamlit_lottie import st_lottie

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Aaron's Portfolio", page_icon=":wheelchair:", layout="wide")


# --- FUNCTION TO LOAD LOTTIE ANIMATIONS ---
def load_lottieurl(url):
    try:
        r = requests.get(url)
        if r.status_code != 200:
            return None
        return r.json()
    except:
        return None


# --- LOAD ASSETS ---
lottie_coding = load_lottieurl("https://assets5.lottiefiles.com/packages/lf20_fcfjwiyb.json")

# --- CUSTOM CSS ---
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# --- NAVIGATION BAR ---
selected = option_menu(
    menu_title=None,
    options=["Home", "Projects", "Contact"],
    icons=["house", "gear", "envelope"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {"padding": "0!important", "background-color": "#fafafa"},
        "icon": {"color": "#2c3e50", "font-size": "25px"},
        "nav-link": {"font-size": "20px", "text-align": "left", "margin": "0px", "--hover-color": "#eee"},
        "nav-link-selected": {"background-color": "#007BFF"},
    }
)

# --- SECTION: HOME ---
if selected == "Home":
    with st.container():
        col1, col2 = st.columns([2, 1])

        with col1:
            st.subheader("Hi, I am Aaron Bracho :wave:")
            st.title("Data Scientist | Mechatronics Engineer")
            st.write(
                """
                I am passionate about transforming data into strategic decisions. 
                With a background in Mechatronics Engineering and a specialization in Data Science,
                I aim to solve complex problems using Machine Learning and creative engineering solutions.
                """
            )
            st.write("[Learn more about me >](https://www.linkedin.com/in/aaron-bracho-moyeda-50549a1a2)")

        with col2:
            st.write("##")
            if lottie_coding:
                st_lottie(lottie_coding, height=200, key="coding")

    st.write("---")

    # Education & Skills
    with st.container():
        col3, col4 = st.columns(2)
        with col3:
            st.subheader("🎓 Education")
            st.markdown("""
            * **Cornerstone Community College** - Data Science Diploma
            * **UVM** - Mechatronics Engineering
            """)

        with col4:
            st.subheader("🛠 Technical Skills")
            st.markdown("""
            * **Languages:** Python (Pandas, NumPy), SQL
            * **Engineering:** Mechanical Design, DC Motors, Circuits
            * **Data:** Streamlit, Tableau, Machine Learning
            """)

# --- SECTION: PROJECTS ---
if selected == "Projects":
    st.title("My Projects")
    st.write("##")

    with st.container():
        col_img, col_text = st.columns((1, 2))

        # REMOVED ANIMATION, ADDED STATIC ICON
        with col_img:
            # Displays a large Wheelchair Emoji instead of animation
            st.markdown(
                """
                <div style="display: flex; justify-content: center; align-items: center; height: 100%;">
                    <span style="font-size: 100px;">🦽</span>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col_text:
            st.subheader("Low-Cost Electric Wheelchair")
            st.markdown("**Role:** Design & Assembly Engineer")
            st.write(
                """
                Development of an accessible mobility system by adapting a conventional manual wheelchair.

                * **Innovation:** Utilized recycled **windshield wiper motors** from cars due to their high torque and cost-effectiveness.
                * **Mechanics:** Designed and manually assembled the transmission system to couple the motors to the wheels, ensuring necessary traction.
                * **Electronics:** Implemented a control system to regulate direction and speed, granting movement autonomy to the user.

                This project demonstrated how ingenious engineering can create high-impact social solutions with limited resources.
                """
            )
            st.markdown(f"[View on GitHub >](https://github.com/abracho7)")

# --- SECTION: CONTACT ---
if selected == "Contact":
    st.title("📬 Get In Touch")
    st.write("##")

    contact_form = """
    <form action="https://formsubmit.co/YOUR_EMAIL_HERE@GMAIL.COM" method="POST">
        <input type="hidden" name="_captcha" value="false">
        <input type="text" name="name" placeholder="Your name" required>
        <input type="email" name="email" placeholder="Your email" required>
        <textarea name="message" placeholder="Your message here" required></textarea>
        <button type="submit">Send</button>
    </form>
    """

    st.markdown("""
    <style>
    input[type=text], input[type=email], textarea {
        width: 100%;
        padding: 12px;
        border: 1px solid #ccc;
        border-radius: 4px;
        box-sizing: border-box;
        margin-top: 6px;
        margin-bottom: 16px;
        resize: vertical;
    }
    button[type=submit] {
        background-color: #007BFF;
        color: white;
        padding: 12px 20px;
        border: none;
        border-radius: 4px;
        cursor: pointer;
    }
    button[type=submit]:hover {
        background-color: #0056b3;
    }
    </style>
    """, unsafe_allow_html=True)

    left_col, right_col = st.columns(2)
    with left_col:
        st.markdown(contact_form, unsafe_allow_html=True)
    with right_col:
        st.write("You can also find me on:")
        st.write("📧 abracho7@gmail.com")
        st.write("🔗 [LinkedIn](https://www.linkedin.com/in/aaron-bracho-moyeda-50549a1a2)")
        st.write("🐙 [GitHub](https://github.com/abracho7)")
    
    
    
    










