# Birthday Card Generator

A beautiful Streamlit application for creating personalized birthday cards with 6 stunning themes.

## Features

- 🎨 **6 Beautiful Themes**: Classic Birthday, Minimalist, Colorful Party, Elegant Gold, Nature Inspired, and Retro Vintage
- 👤 **Personalization**: Add recipient's name and custom messages
- 🖼️ **Real-time Preview**: See your card as you customize it
- 📥 **High-Quality Download**: Download cards as PNG images
- 📱 **Responsive Design**: Works on desktop and mobile devices

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
streamlit run birthday_card_generator.py
```

## Usage

1. **Enter Recipient's Name**: Add the birthday person's name in the sidebar
2. **Add Custom Message**: Write a personalized message (optional)
3. **Choose Theme**: Select from 6 beautiful themes
4. **Preview**: See your card in real-time
5. **Download**: Generate and download your card as a high-quality PNG

## Themes Available

- **Classic Birthday**: Traditional red and pink gradient with gift icon
- **Minimalist**: Clean, simple design with subtle colors
- **Colorful Party**: Vibrant yellow to red gradient with party vibes
- **Elegant Gold**: Sophisticated black background with gold text
- **Nature Inspired**: Green gradient with natural feel
- **Retro Vintage**: Purple and pink vintage-style design

## Technical Details

- Built with Streamlit for the web interface
- Uses PIL (Pillow) for image generation and manipulation
- Responsive CSS styling for better user experience
- Base64 encoding for image downloads
- Text wrapping for long messages

## Customization

You can easily customize the themes by modifying the `THEMES` dictionary in the code. Each theme includes:
- Background color
- Text color
- Accent color
- CSS gradient
- Theme icon

Enjoy creating beautiful birthday cards! 🎉