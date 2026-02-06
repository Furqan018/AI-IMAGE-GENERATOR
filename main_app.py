import streamlit as st
from working_generator import WorkingImageGenerator
import os

# Disable Flax
os.environ["DISABLE_FLAX"] = "1"

# Custom CSS for attractive interface
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Poppins', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .stTitle {
        color: #ffffff;
        font-family: 'Poppins', sans-serif;
        font-weight: 700;
        text-align: center;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        margin-bottom: 30px;
    }
    
    .subtitle {
        color: #e8eaf6;
        text-align: center;
        font-size: 18px;
        margin-bottom: 40px;
        font-weight: 300;
    }
    
    .stTextInput > div > div > input {
        border-radius: 15px;
        border: 2px solid #ffffff;
        background-color: rgba(255, 255, 255, 0.9);
        color: #333;
        font-size: 16px;
        padding: 15px;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #ffd700;
        box-shadow: 0 0 10px rgba(255, 215, 0, 0.5);
        background-color: #ffffff;
    }
    
    .stButton > button {
        background: linear-gradient(45deg, #ffd700, #ffed4e);
        color: #333;
        border-radius: 25px;
        border: none;
        padding: 15px 30px;
        font-size: 18px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton > button:hover {
        background: linear-gradient(45deg, #ffed4e, #ffd700);
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }
    
    .generated-image {
        border-radius: 20px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.3);
        transition: all 0.3s ease;
        border: 3px solid #ffffff;
    }
    
    .generated-image:hover {
        transform: scale(1.05);
        box-shadow: 0 12px 35px rgba(0,0,0,0.4);
    }
    
    .stSidebar {
        background: rgba(255, 255, 255, 0.1) !important;
        backdrop-filter: blur(10px);
    }
    
    .stSlider > div > div > div > div {
        background: linear-gradient(45deg, #ffd700, #ffed4e);
    }
    
    .success-message {
        background: linear-gradient(45deg, #4CAF50, #45a049);
        color: white;
        padding: 15px;
        border-radius: 15px;
        text-align: center;
        font-weight: 600;
        margin: 20px 0;
    }
    
    .example-button {
        background: rgba(255, 255, 255, 0.2);
        color: white;
        border: 1px solid rgba(255, 255, 255, 0.3);
        border-radius: 10px;
        padding: 8px 15px;
        margin: 5px;
        transition: all 0.3s ease;
        font-size: 14px;
    }
    
    .example-button:hover {
        background: rgba(255, 255, 255, 0.3);
        transform: scale(1.05);
    }
    
    .footer {
        text-align: center;
        color: #e8eaf6;
        margin-top: 50px;
        font-size: 14px;
        opacity: 0.8;
    }
    
    .card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 25px;
        margin: 20px 0;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
</style>
""", unsafe_allow_html=True)

st.title("🎨✨ AI Image Generator ✨🎨")
st.markdown('<p class="subtitle">Transform your ideas into stunning artwork with cutting-edge AI technology</p>', unsafe_allow_html=True)

@st.cache_resource
def load_generator():
    generator = WorkingImageGenerator()
    generator.load_model()
    return generator

generator = load_generator()

# Sidebar for settings
with st.sidebar:
    st.header("⚙️ Settings & Inspiration")
    num_images = st.slider("📸 Number of Images", 1, 5, 1)
    st.markdown("---")
    st.markdown("**💡 Prompt Examples:**")
    examples = [
        "a beautiful sunset over mountains",
        "a cute cat wearing sunglasses",
        "cyberpunk city at night",
        "waterfall in a forest",
        "astronaut on mars"
    ]
    for example in examples:
        if st.button(example, key=example, help=f"Try: {example}"):
            st.session_state.prompt = example
    st.markdown("---")
    st.markdown("**🚫 Negative Prompt Examples:**")
    neg_examples = [
        "blurry, low quality, distorted",
        "ugly, deformed, disfigured",
        "poorly drawn, bad anatomy",
        "extra limbs, mutated hands"
    ]
    for neg in neg_examples:
        if st.button(neg, key=neg, help=f"Avoid: {neg}"):
            st.session_state.negative_prompt = neg

# Main content
st.markdown('<div class="card">', unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    prompt = st.text_input("✨ Enter your prompt:", value=st.session_state.get('prompt', ''), placeholder="Describe the image you want to generate...")
with col2:
    negative_prompt = st.text_input("🚫 Negative prompt (optional):", value=st.session_state.get('negative_prompt', ''), placeholder="What to avoid in the image...")

if st.button("🚀 Generate Images", type="primary"):
    if prompt.strip():
        with st.spinner("🎨 Creating your masterpiece... This may take a few moments."):
            filenames = generator.generate_images(prompt, num_images, negative_prompt=negative_prompt)
            if filenames:
                st.markdown('<div class="success-message">✅ Generated {len(filenames)} image(s) successfully!</div>', unsafe_allow_html=True)
                cols = st.columns(min(len(filenames), 3))
                for i, filename in enumerate(filenames):
                    with cols[i % 3]:
                        st.image(f"generated_images/{filename}", caption=f"🎭 Image {i+1}", use_column_width=True, output_format="PNG")
            else:
                st.error("❌ Failed to generate images. Please try again.")
    else:
        st.warning("⚠️ Please enter a prompt.")
st.markdown('</div>', unsafe_allow_html=True)

# Tips section
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("### 💡 Pro Tips for Better Images")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("**🎯 Be Specific**")
    st.markdown("Add details like style, lighting, mood")
with col2:
    st.markdown("**🎨 Use Descriptors**")
    st.markdown("photorealistic, cartoon, oil painting, etc.")
with col3:
    st.markdown("**🚫 Negative Prompts**")
    st.markdown("Avoid unwanted elements in your images")
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="footer">Made with ❤️ using Stable Diffusion & Streamlit | Powered by RTX 4050 GPU</div>', unsafe_allow_html=True)