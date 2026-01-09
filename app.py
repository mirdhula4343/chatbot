import streamlit as st
import google.generativeai as genai

# --- 1. API SETUP ---
# WARNING: Keep your API Key secret! (Using your provided key for now)
API_KEY = "AIzaSyA2m473JTtIOhjTMWZol9rqkerYB_xqcYY"
genai.configure(api_key=API_KEY)

# Use gemini-1.5-flash or gemini-2.0-flash for best stability in early 2026
model = genai.GenerativeModel('gemini-2.5-flash') 

# --- 2. PREMIUM PURPLE THEME WITH DOODLES (CSS) ---
st.set_page_config(page_title="Purple Pro Planner", page_icon="💜", layout="centered")

st.markdown("""
    <style>
    /* Main Background with Doodle Pattern */
    .stApp {
        background-color: #1e0533;
        background-image: 
            radial-gradient(#7d2ae8 0.5px, transparent 0.5px), 
            radial-gradient(#7d2ae8 0.5px, #1e0533 0.5px);
        background-size: 40px 40px;
        background-position: 0 0, 20px 20px;
        color: #ffffff;
    }
    
    /* Decorative Doodle Icons */
    .stApp::before {
        content: "✨";
        position: fixed;
        top: 10%;
        left: 5%;
        font-size: 50px;
        opacity: 0.1;
        transform: rotate(-15deg);
    }
    .stApp::after {
        content: "🚀";
        position: fixed;
        bottom: 10%;
        right: 5%;
        font-size: 60px;
        opacity: 0.1;
        transform: rotate(20deg);
    }

    /* Content Glassmorphism */
    .main-container {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        padding: 30px;
        border-radius: 20px;
        border: 1px solid rgba(125, 42, 232, 0.3);
    }

    h1, h2, h3 {
        color: #e0b0ff !important;
        text-align: center;
        font-family: 'Inter', sans-serif;
    }

    /* Style the Sidebar */
    [data-testid="stSidebar"] {
        background-color: #120221;
        border-right: 1px solid #7d2ae8;
    }

    /* Style Buttons */
    .stButton>button {
        background: linear-gradient(90deg, #7d2ae8, #a35dff);
        color: white;
        border-radius: 12px;
        border: none;
        padding: 12px 24px;
        transition: 0.4s ease;
        width: 100%;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0px 5px 15px rgba(125, 42, 232, 0.4);
        border: 1px solid white;
    }

    /* Schedule Card Container */
    .schedule-card {
        background: rgba(18, 2, 33, 0.8);
        padding: 25px;
        border-radius: 15px;
        border: 2px solid #7d2ae8;
        margin-top: 25px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    }
    
    /* Markdown Table Styling */
    table {
        color: white;
        background-color: rgba(255,255,255,0.05);
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# Wrap everything in a div for layout control
st.markdown('<div class="main-container">', unsafe_allow_html=True)

# --- 3. UI LAYOUT ---
st.title("✨ AI Course Designer")
st.write("Get a sleek, high-speed study roadmap.")

# User Inputs
col1, col2, col3 = st.columns(3)
with col1:
    lang = st.selectbox("Language", ["Python", "Java", "C", "JavaScript", "Rust"])
with col2:
    lvl = st.selectbox("Level", ["Easy", "Medium", "Advanced"])
with col3:
    dur = st.selectbox("Time", ["4 Weeks", "2 Months", "Long Term"])

# --- 4. LOGIC & PROMPT ---
if st.button("Generate My Purple Roadmap 🚀"):
    # Prompt designed for ultra-short, attractive output
    prompt = f"""
    Act as a high-end coding bootcamp coach. 
    Create a VERY SHORT and VISUALLY ATTRACTIVE study table for {lang}.
    Level: {lvl} | Duration: {dur}
    
    Rules:
    - Use emojis for every line.
    - Output a Markdown TABLE only.
    - Table columns: "Period", "Topic", "Action Item".
    - Max 6 rows total.
    - Keep topics under 4 words.
    - Add one '💡 Pro Tip' at the end.
    """

    with st.spinner("✨ Crafting your aesthetic plan..."):
        try:
            response = model.generate_content(prompt)
            
            # Display result in a styled card
            st.markdown('<div class="schedule-card">', unsafe_allow_html=True)
            st.markdown(f"### 🗓️ {lang} Fast-Track ({lvl})")
            st.markdown(response.text)
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.balloons() 
        except Exception as e:
            st.error(f"Error: {e}")

st.markdown('</div>', unsafe_allow_html=True) # End main-container

# Footer 
st.markdown("<br><p style='font-size: 0.8em; opacity: 0.6; text-align: center;'>Powered by Gemini AI • Purple Edition • 2026</p>", unsafe_allow_html=True)