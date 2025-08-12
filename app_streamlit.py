import streamlit as st
from pathlib import Path
import subprocess, os, time

st.title('AI 3-Hour Video Generator (Streamlit demo)')

st.sidebar.header('Settings')
mode = st.sidebar.selectbox('Mode', ['Stability API', 'SDXL + RIFE'])
prompt = st.text_area('Prompt', value='Epic cinematic landscape with dramatic lighting', height=120)
quick_test = st.sidebar.checkbox('Quick Test (20s)', True)
fps = st.sidebar.number_input('FPS', min_value=6, max_value=30, value=12)
width = st.sidebar.selectbox('Width', [256,384,512,640,720], index=2)
height = st.sidebar.selectbox('Height', [144,216,288,360,480], index=2)

st.write('Mode:', mode)
st.write('Prompt preview:', prompt[:200])

st.write('Enter your Stability API key (will not be saved to disk).')
stability_key = st.text_input('Stability API Key', type='password')

if st.button('Generate (demo)'):
    duration = 20 if quick_test else 60
    st.info('Running demo generator (no external APIs). This produces a small animated MP4.')
    tmpdir = Path('outputs')
    tmpdir.mkdir(exist_ok=True)
    out = tmpdir / f'demo_streamlit_{int(time.time())}.mp4'
    # create demo frames using ffmpeg drawtext (if available) - fallback to python PIL
    try:
        # Use ffmpeg to create a color test video quickly
        cmd = ['ffmpeg','-y','-f','lavfi','-i',f"color=c=blue:s={width}x{height}:d={duration}",'-c:v','libx264','-pix_fmt','yuv420p',str(out)]
        subprocess.run(cmd, check=True)
    except Exception as e:
        # fallback: create frames with PIL
        from PIL import Image, ImageDraw
        frames = []
        total = duration * fps
        for i in range(total):
            img = Image.new('RGB',(width,height),(50+i*2%255,100,150))
            d = ImageDraw.Draw(img)
            d.text((10,10), f"{prompt[:30]} - frame {i+1}", fill=(255,255,255))
            p = tmpdir / f'frame_{i:05d}.png'
            img.save(p)
        # assemble
        cmd = ['ffmpeg','-y','-r',str(fps),'-f','image2','-i', str(tmpdir / 'frame_%05d.png'), '-c:v','libx264','-pix_fmt','yuv420p', str(out)]
        subprocess.run(cmd, check=True)
    st.video(str(out))
    st.success(f'Generated demo saved to {out}')
