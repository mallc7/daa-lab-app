import streamlit as st
import base64
import os

def get_font_base64(font_path):
    if os.path.exists(font_path):
        with open(font_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return ""

def inject_cyberpunk_css():
    base_dir = os.path.dirname(__file__)
    ironspace_path = os.path.join(base_dir, "fonts", "ironspace", "Ironspace-Grunge.ttf")
    normalmode_path = os.path.join(base_dir, "fonts", "normalmode", "NormalMode.ttf")

    ironspace_b64 = get_font_base64(ironspace_path)
    normalmode_b64 = get_font_base64(normalmode_path)

    font_faces = ""
    if ironspace_b64:
        font_faces += f"""
        @font-face {{
            font-family: 'Ironspace';
            src: url(data:font/ttf;base64,{ironspace_b64}) format('truetype');
            font-weight: normal;
            font-style: normal;
        }}
        """
    if normalmode_b64:
        font_faces += f"""
        @font-face {{
            font-family: 'NormalMode';
            src: url(data:font/ttf;base64,{normalmode_b64}) format('truetype');
            font-weight: normal;
            font-style: normal;
        }}
        """

    css = f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;800;900&family=Rajdhani:wght@500;600;700&family=Share+Tech+Mono&display=swap');

    {font_faces}

    /* Blade Runner / Cyberpunk Color Palette Theme */
    /*
       Palette:
       Background: #080c0d
       Panel / Card: #14221c & #0e3e4a
       Cyber Teal / Cyan: #4b9296 / #215c6d
       Sage Green / Neon Green: #83b389 / #3b6e4d
       Crimson Red: #9c0d28 / #a80824
       Slate: #3e4a54
       Text Main: #d4e6e5
    */

    html, body, [class*="css"]  {{
        background-color: #080c0d !important;
        color: #d4e6e5 !important;
        font-family: 'Rajdhani', 'Share Tech Mono', sans-serif;
    }}

    /* Hide standard header/footer menu from streamlit */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}

    /* Global container padding adjustment */
    .block-container {{
        padding-top: 1rem !important;
        padding-bottom: 7rem !important;
        max-width: 95% !important;
    }}

    /* Cyberpunk Scanlines Background overlay */
    body::before {{
        content: " ";
        display: block;
        position: fixed;
        top: 0; left: 0; bottom: 0; right: 0;
        background: linear-gradient(rgba(18, 16, 16, 0) 50%, rgba(0, 0, 0, 0.25) 50%);
        background-size: 100% 4px;
        z-index: 99999;
        pointer-events: none;
        opacity: 0.35;
    }}

    /* Header styling */
    .cyber-header {{
        background: linear-gradient(135deg, #0e2723 0%, #14221c 50%, #0a171d 100%);
        border: 2px solid #3b6e4d;
        box-shadow: 0 0 15px rgba(75, 146, 150, 0.3), inset 0 0 10px rgba(156, 13, 40, 0.2);
        border-radius: 4px;
        margin-bottom: 20px;
        position: relative;
        overflow: hidden;
    }}

    .cyber-header::after {{
        content: '';
        position: absolute;
        bottom: 0; right: 0; width: 100%; height: 2px;
        background: linear-gradient(90deg, transparent, #a80824, #4b9296, transparent);
    }}

    .title-ironspace {{
        font-family: 'Ironspace', 'Orbitron', monospace;
        font-size: 26px;
        color: #83b389;
        text-shadow: 0 0 8px rgba(131, 179, 137, 0.6), 2px 2px 0px #000;
        letter-spacing: 2px;
        text-transform: uppercase;
    }}

    .subtitle-normalmode {{
        font-family: 'NormalMode', 'Share Tech Mono', monospace;
        font-size: 22px;
        color: #4b9296;
        text-shadow: 0 0 5px rgba(75, 146, 150, 0.5);
        letter-spacing: 1px;
    }}

    /* Cyber Card Container */
    .cyber-card {{
        background-color: #111a18;
        border: 1px solid #215c6d;
        border-left: 4px solid #a80824;
        box-shadow: 0 4px 12px rgba(0,0,0,0.5), inset 0 0 8px rgba(33, 92, 109, 0.2);
        padding: 18px;
        border-radius: 4px;
        margin-bottom: 20px;
    }}

    /* Cyberpunk Buttons */
    .stButton>button {{
        background: linear-gradient(90deg, #14221c 0%, #0e3e4a 100%) !important;
        color: #83b389 !important;
        border: 1px solid #4b9296 !important;
        border-left: 3px solid #a80824 !important;
        font-family: 'Orbitron', sans-serif !important;
        font-size: 14px !important;
        font-weight: 600 !important;
        letter-spacing: 1.5px !important;
        text-transform: uppercase !important;
        padding: 10px 24px !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 0 10px rgba(14, 62, 74, 0.4) !important;
    }}

    .stButton>button:hover {{
        background: linear-gradient(90deg, #a80824 0%, #14221c 100%) !important;
        color: #ffffff !important;
        border-color: #83b389 !important;
        box-shadow: 0 0 15px rgba(168, 8, 36, 0.8), 0 0 5px rgba(131, 179, 137, 0.8) !important;
        transform: translateY(-1px);
    }}

    /* Text Inputs & Selectboxes */
    .stTextInput>div>div>input, .stNumberInput>div>div>input {{
        background-color: #0d1618 !important;
        color: #83b389 !important;
        border: 1px solid #215c6d !important;
        font-family: 'Share Tech Mono', monospace !important;
        font-size: 16px !important;
        border-radius: 2px !important;
    }}

    .stTextInput>div>div>input:focus, .stNumberInput>div>div>input:focus {{
        border-color: #a80824 !important;
        box-shadow: 0 0 8px rgba(168, 8, 36, 0.6) !important;
    }}

    /* Table styling */
    .cyber-table {{
        width: 100%;
        border-collapse: collapse;
        margin: 15px 0;
        font-family: 'Share Tech Mono', monospace;
    }}

    .cyber-table th {{
        background-color: #0e3e4a;
        color: #83b389;
        border: 1px solid #215c6d;
        padding: 10px;
        text-align: center;
        font-family: 'Orbitron', sans-serif;
        font-size: 13px;
        letter-spacing: 1px;
    }}

    .cyber-table td {{
        background-color: #0f191b;
        color: #d4e6e5;
        border: 1px solid #1c363b;
        padding: 8px 12px;
        text-align: center;
        font-size: 15px;
    }}

    .cyber-table tr:nth-child(even) td {{
        background-color: #14221c;
    }}

    /* Result Highlight Badge */
    .result-badge {{
        background: linear-gradient(135deg, #14221c, #0e3e4a);
        border: 2px solid #83b389;
        border-left: 6px solid #a80824;
        box-shadow: 0 0 15px rgba(131, 179, 137, 0.4);
        padding: 15px 25px;
        border-radius: 4px;
        margin: 15px 0;
        display: inline-block;
    }}

    .result-title {{
        font-family: 'Orbitron', sans-serif;
        font-size: 18px;
        color: #4b9296;
        text-transform: uppercase;
        letter-spacing: 2px;
    }}

    .result-val {{
        font-family: 'Share Tech Mono', monospace;
        font-size: 24px;
        color: #83b389;
        font-weight: bold;
        text-shadow: 0 0 8px rgba(131, 179, 137, 0.7);
    }}

    /* Fixed Cyber Footer */
    .cyber-footer {{
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: #060a0b;
        border-top: 2px solid #215c6d;
        box-shadow: 0 -4px 15px rgba(0,0,0,0.8);
        padding: 8px 25px;
        z-index: 999999;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-family: 'Share Tech Mono', monospace;
        font-size: 13px;
        color: #83b389;
    }}

    .footer-left {{
        display: flex;
        gap: 15px;
        align-items: center;
    }}

    .footer-right {{
        color: #4b9296;
        font-weight: 600;
        text-align: right;
    }}

    .footer-badge {{
        background: #9c0d28;
        color: #ffffff;
        padding: 2px 8px;
        border-radius: 2px;
        font-family: 'Orbitron', sans-serif;
        font-size: 11px;
        letter-spacing: 1px;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
