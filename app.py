import streamlit as st
import base64
from PIL import Image, ImageDraw, ImageFont
import io
import textwrap

# Configure page
st.set_page_config(
    page_title="Birthday Card Generator",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    
    .theme-card {
        border: 2px solid #e0e0e0;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        transition: all 0.3s ease;
    }
    
    .theme-card:hover {
        border-color: #667eea;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.15);
    }
    
    .card-preview {
        border-radius: 15px;
        padding: 2rem;
        text-align: center;
        min-height: 300px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
    }
    
    .download-btn {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-weight: bold;
        cursor: pointer;
        transition: transform 0.2s ease;
    }
    
    .download-btn:hover {
        transform: translateY(-2px);
    }
</style>
""", unsafe_allow_html=True)

# Theme definitions
THEMES = {
    "Classic Birthday": {
        "bg_color": "#FF6B6B",
        "text_color": "#FFFFFF",
        "accent_color": "#FFE66D",
        "gradient": "linear-gradient(135deg, #FF6B6B 0%, #FF8E53 50%, #FF6B9D 100%)",
        "icon": "🎁"
    },
    "Minimalist": {
        "bg_color": "#F8F9FA",
        "text_color": "#2C3E50",
        "accent_color": "#3498DB",
        "gradient": "linear-gradient(135deg, #F8F9FA 0%, #E9ECEF 100%)",
        "icon": "💝"
    },
    "Colorful Party": {
        "bg_color": "#FFD93D",
        "text_color": "#FFFFFF",
        "accent_color": "#FF6B35",
        "gradient": "linear-gradient(135deg, #FFD93D 0%, #FF6B35 50%, #E74C3C 100%)",
        "icon": "🎉"
    },
    "Elegant Gold": {
        "bg_color": "#1A1A1A",
        "text_color": "#FFD700",
        "accent_color": "#FFA500",
        "gradient": "linear-gradient(135deg, #1A1A1A 0%, #2C2C2C 50%, #000000 100%)",
        "icon": "✨"
    },
    "Nature Inspired": {
        "bg_color": "#27AE60",
        "text_color": "#FFFFFF",
        "accent_color": "#F1C40F",
        "gradient": "linear-gradient(135deg, #27AE60 0%, #2ECC71 50%, #16A085 100%)",
        "icon": "🌿"
    },
    "Retro Vintage": {
        "bg_color": "#8E44AD",
        "text_color": "#FFFFFF",
        "accent_color": "#F39C12",
        "gradient": "linear-gradient(135deg, #8E44AD 0%, #9B59B6 50%, #E91E63 100%)",
        "icon": "🌟"
    }
}

def create_birthday_card(theme_name, recipient_name, custom_message, width=800, height=600):
    """Create a birthday card image with the specified theme and message"""
    theme = THEMES[theme_name]
    
    # Create image
    img = Image.new('RGB', (width, height), color=theme["bg_color"])
    draw = ImageDraw.Draw(img)
    
    # Try to use a nice font, fallback to default if not available
    try:
        title_font = ImageFont.truetype("arial.ttf", 48)
        name_font = ImageFont.truetype("arial.ttf", 36)
        message_font = ImageFont.truetype("arial.ttf", 24)
        icon_font = ImageFont.truetype("arial.ttf", 60)
    except:
        title_font = ImageFont.load_default()
        name_font = ImageFont.load_default()
        message_font = ImageFont.load_default()
        icon_font = ImageFont.load_default()
    
    # Draw icon
    icon_text = theme["icon"]
    icon_bbox = draw.textbbox((0, 0), icon_text, font=icon_font)
    icon_width = icon_bbox[2] - icon_bbox[0]
    draw.text(((width - icon_width) // 2, 80), icon_text, 
              fill=theme["accent_color"], font=icon_font)
    
    # Draw "Happy Birthday" title
    title_text = "Happy Birthday"
    title_bbox = draw.textbbox((0, 0), title_text, font=title_font)
    title_width = title_bbox[2] - title_bbox[0]
    draw.text(((width - title_width) // 2, 180), title_text, 
              fill=theme["text_color"], font=title_font)
    
    # Draw recipient name
    if recipient_name:
        name_bbox = draw.textbbox((0, 0), recipient_name, font=name_font)
        name_width = name_bbox[2] - name_bbox[0]
        draw.text(((width - name_width) // 2, 250), recipient_name, 
                  fill=theme["text_color"], font=name_font)
    
    # Draw custom message (with text wrapping)
    if custom_message:
        # Wrap text to fit the card
        wrapped_text = textwrap.fill(custom_message, width=40)
        lines = wrapped_text.split('\n')
        
        y_offset = 320
        for line in lines:
            line_bbox = draw.textbbox((0, 0), line, font=message_font)
            line_width = line_bbox[2] - line_bbox[0]
            draw.text(((width - line_width) // 2, y_offset), line, 
                      fill=theme["text_color"], font=message_font)
            y_offset += 35
    else:
        # Default message
        default_msg = "Hope your special day brings you\nall the happiness you deserve!"
        lines = default_msg.split('\n')
        y_offset = 320
        for line in lines:
            line_bbox = draw.textbbox((0, 0), line, font=message_font)
            line_width = line_bbox[2] - line_bbox[0]
            draw.text(((width - line_width) // 2, y_offset), line, 
                      fill=theme["text_color"], font=message_font)
            y_offset += 35
    
    return img

def get_image_download_link(img, filename):
    """Generate a download link for the image"""
    buffered = io.BytesIO()
    img.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    href = f'<a href="data:image/png;base64,{img_str}" download="{filename}" class="download-btn">📥 Download Card</a>'
    return href

# Main app
def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🎂 Birthday Card Generator</h1>
        <p>Create beautiful, personalized birthday cards with stunning themes</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar for inputs
    st.sidebar.header("🎨 Customize Your Card")
    
    # Recipient name input
    recipient_name = st.sidebar.text_input(
        "👤 Recipient's Name",
        placeholder="Enter the birthday person's name",
        help="The name that will appear on the card"
    )
    
    # Custom message input
    custom_message = st.sidebar.text_area(
        "💌 Custom Message (Optional)",
        placeholder="Add a personal touch to your message...",
        height=100,
        help="Leave empty for default message"
    )
    
    # Theme selection
    st.sidebar.header("🎭 Choose a Theme")
    selected_theme = st.sidebar.selectbox(
        "Select Theme",
        list(THEMES.keys()),
        help="Choose from 6 beautiful themes"
    )
    
    # Display theme preview in sidebar
    theme = THEMES[selected_theme]
    st.sidebar.markdown(f"""
    <div style="background: {theme['gradient']}; padding: 1rem; border-radius: 10px; text-align: center; color: {theme['text_color']}; margin: 1rem 0;">
        <div style="font-size: 2rem;">{theme['icon']}</div>
        <div style="font-weight: bold; margin-top: 0.5rem;">{selected_theme}</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("🖼️ Card Preview")
        
        # Create and display the card
        card_img = create_birthday_card(selected_theme, recipient_name, custom_message)
        st.image(card_img, use_column_width=True)
        
        # Display current settings
        st.info(f"""
        **Current Settings:**
        - **Theme:** {selected_theme}
        - **Recipient:** {recipient_name if recipient_name else "Not specified"}
        - **Custom Message:** {"Yes" if custom_message else "Using default message"}
        """)
    
    with col2:
        st.header("📋 Theme Gallery")
        
        # Display all themes as a gallery
        for theme_name, theme_data in THEMES.items():
            with st.container():
                st.markdown(f"""
                <div class="theme-card" style="background: {theme_data['gradient']}; color: {theme_data['text_color']};">
                    <div style="display: flex; align-items: center; justify-content: space-between;">
                        <div>
                            <div style="font-size: 1.5rem; margin-bottom: 0.5rem;">{theme_data['icon']} {theme_name}</div>
                            <div style="opacity: 0.8; font-size: 0.9rem;">Click theme selector to preview</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        
        st.header("💡 Tips")
        st.markdown("""
        - **Personalize:** Add the recipient's name for a personal touch
        - **Custom Message:** Write your own heartfelt message or use our default
        - **Theme Selection:** Each theme has its own personality - choose what fits best
        - **Download:** Click the download button to save your card as a PNG image
        - **High Quality:** Cards are generated in high resolution for printing
        """)
    
    # Download section
    st.header("📥 Download Your Card")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🎨 Generate & Download Card", type="primary", use_container_width=True):
            # Create the final card
            final_card = create_birthday_card(selected_theme, recipient_name, custom_message)
            
            # Generate filename
            filename = f"birthday_card_{recipient_name.replace(' ', '_') if recipient_name else 'friend'}_{selected_theme.replace(' ', '_').lower()}.png"
            
            # Create download link
            download_link = get_image_download_link(final_card, filename)
            
            st.success("🎉 Card generated successfully!")
            st.markdown(download_link, unsafe_allow_html=True)
            
            # Show the final card one more time
            st.image(final_card, caption=f"Your {selected_theme} birthday card", use_column_width=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 2rem 0;">
        <p>Made with ❤️ for spreading birthday joy | Built with Streamlit</p>
        <p>🎂 Create memorable birthday cards in seconds!</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()