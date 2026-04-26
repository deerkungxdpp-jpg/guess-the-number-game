import streamlit as st
import random
import base64

st.title("🎮 เกมทายใจปริศนา (Guess the Number)")
st.write("ลองทายตัวเลขระหว่าง **1 ถึง 100** ดูสิว่าคุณจะทายถูกในกี่ครั้ง!")

if 'random_number' not in st.session_state:
    st.session_state.random_number = random.randint(1, 100)
    st.session_state.count = 0
    st.session_state.game_over = False

guessnum = st.number_input("ใส่ตัวเลขของคุณตรงนี้:", min_value=1, max_value=100, step=1)

# 4. ปุ่มกดยืนยันคำตอบ
if st.button("ทายเลย!"):
    
    # 😈 --- ส่วนของกับดักแกล้งเพื่อน --- 😈
    # สมมติว่าถ้าเพื่อนพิมพ์เลข 67 ให้ผีโผล่ (เปลี่ยนเลข 67 เป็นเลขอื่นได้ตามใจชอบ)
    # 😈 --- โหมดสิงจอ (Fullscreen Jumpscare) --- 😈
    if guessnum == 67: # (ใส่เลขรหัสลับของคุณ)
        
        # 1. ใช้เทคนิคอ่านไฟล์วิดีโอแล้วแปลงเป็นโค้ด Base64
        # (ถ้าตอนแรกรันไม่ผ่านเพราะหาไฟล์ไม่เจอ ให้เอาที่อยู่ไฟล์แบบยาวๆ ใส่แทน "jumpscare.mp4" นะครับ)
        with open("jumpscare.mp4.mp4", "rb") as video_file:
            video_bytes = video_file.read()
        encoded_video = base64.b64encode(video_bytes).decode()

        # 2. ฝังโค้ด CSS ทะลวงกรอบ Streamlit สั่งให้เต็มจอ 100vw x 100vh จอดำ
        fullscreen_html = f"""
        <style>
        .jumpscare-video {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            object-fit: cover;
            z-index: 99999; 
            background-color: black;
        }}
        </style>
        <video class="jumpscare-video" autoplay>
            <source src="data:video/mp4;base64,{encoded_video}" type="video/mp4">
        </video>
        """
        
        # สั่งรันโค้ด HTML และหยุดโปรแกรมเกมทันที
        st.markdown(fullscreen_html, unsafe_allow_html=True)
        st.stop()
    # ---------------------------------

    if not st.session_state.game_over:
        st.session_state.count += 1 
        
        if guessnum == st.session_state.random_number:
            st.success(f"🎉 ยินดีด้วย! คุณทายถูกแล้ว เลขปริศนาคือ {st.session_state.random_number}")
            st.info(f"คุณใช้ความพยายามไปทั้งหมด: {st.session_state.count} ครั้ง")
            st.session_state.game_over = True 
        elif guessnum < st.session_state.random_number:
            st.warning("👇 น้อยไป ลองเพิ่มเลขดูนะ!")
        elif guessnum > st.session_state.random_number:
            st.warning("👆 มากไป ลองลดเลขดูนะ!")

# 5. ปุ่มสำหรับเริ่มเกมใหม่
st.markdown("---") 
if st.button("🔄 เริ่มเกมใหม่"):
    st.session_state.random_number = random.randint(1, 100)
    st.session_state.count = 0
    st.session_state.game_over = False
    st.rerun()