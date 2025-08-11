import pyautogui
import speech_recognition as sr
import time

# Fungsi aksi
def scroll_page(direction):
    if direction == 'down':
        pyautogui.scroll(-100)
        print("[ACTION] Scroll ke bawah")
    elif direction == 'up':
        pyautogui.scroll(100)
        print("[ACTION] Scroll ke atas")

def reload_page():
    pyautogui.hotkey("ctrl", "r")
    print("[ACTION] Reload halaman (Ctrl+R)")

def callback(recognizer, audio):
    try:
        command = recognizer.recognize_google(audio, language="id-ID").lower()
        print(f"[VOICE] Terdeteksi: \"{command}\"")

        if "ganti" in command:
            scroll_page("down")
        elif "balik" in command:
            scroll_page("up")
        elif "pulang" in command:
            reload_page()
        else:
            print("[INFO] Perintah tidak dikenali, abaikan.")
    except sr.UnknownValueError:
        print("[ERROR] Tidak bisa mengenali suara.")
    except sr.RequestError as e:
        print(f"[ERROR] Gagal akses Google API: {e}")

def main():
    r = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        r.adjust_for_ambient_noise(source)
        print("🟢 Mikrofon aktif terus... Ucapkan 'ganti', 'balik', atau 'ulang'")

    # Jalankan pendengar background
    stop_listening = r.listen_in_background(mic, callback)

    try:
        while True:
            time.sleep(0.1)  # biarkan thread background bekerja
    except KeyboardInterrupt:
        print("\n🛑 Program dihentikan.")
        stop_listening(wait_for_stop=False)

if __name__ == "__main__":
    main()
