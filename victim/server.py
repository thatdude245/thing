import socket
import threading
import json
import pyautogui
import time
import os
import base64
import io
from PIL import Image
import tkinter as tk
import tkinter.filedialog
import tkinter.messagebox
import subprocess
import platform

class RemoteServer:
    def __init__(self, host='0.0.0.0', port=9999):
        self.host = host
        self.port = port
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.socket.bind((host, port))
        self.socket.listen(5)
        self.clients = []

    def start(self):
        print(f"[SERVER] Listening on {self.host}:{self.port}")
        while True:
            conn, addr = self.socket.accept()
            print(f"[SERVER] Client connected: {addr}")
            self.clients.append(conn)
            thread = threading.Thread(target=self.handle_client, args=(conn, addr))
            thread.daemon = True
            thread.start()

    def handle_client(self, conn, addr):
        try:
            while True:
                data = conn.recv(4096)
                if not data:
                    break
                try:
                    msg = json.loads(data.decode('utf-8'))
                except:
                    continue
                action = msg.get('action')

                if action == 'screenshot':
                    self.send_screenshot(conn)
                elif action == 'mouse_move':
                    pyautogui.moveTo(msg['x'], msg['y'])
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'mouse_click':
                    pyautogui.click(button=msg.get('button', 'left'), clicks=msg.get('clicks', 1))
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'mouse_drag':
                    pyautogui.moveTo(msg['start_x'], msg['start_y'])
                    pyautogui.dragTo(msg['end_x'], msg['end_y'], duration=0.5)
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'key_press':
                    pyautogui.press(msg['key'])
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'type_text':
                    pyautogui.typewrite(msg['text'])
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'hotkey':
                    pyautogui.hotkey(*msg['keys'])
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'file_transfer':
                    self.handle_file_transfer(conn, msg)
                elif action == 'troll_alert':
                    self.show_troll_alert(msg.get('title', 'System Error'), msg.get('message', 'Something went wrong!'))
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'troll_sound':
                    self.play_troll_sound()
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'troll_fullscreen':
                    self.show_troll_fullscreen()
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'troll_lock':
                    self.troll_lock_screen()
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'troll_ransom':
                    self.show_ransom_note()
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'troll_typewriter':
                    self.typewriter_effect(msg.get('text', 'Hello World!'))
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'troll_confetti':
                    self.confetti_effect()
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'troll_cursor':
                    self.troll_cursor()
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'troll_blink':
                    self.screen_blink()
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'troll_reverse':
                    self.reverse_screen()
                    conn.send(json.dumps({'status': 'ok'}).encode())
                elif action == 'troll_earthquake':
                    self.earthquake_effect()
                    conn.send(json.dumps({'status': 'ok'}).encode())

        except Exception as e:
            print(f"[SERVER] Error: {e}")
        finally:
            if conn in self.clients:
                self.clients.remove(conn)
            conn.close()
            print(f"[SERVER] Client disconnected: {addr}")

    def send_screenshot(self, conn):
        try:
            screenshot = pyautogui.screenshot()
            buffered = io.BytesIO()
            screenshot.save(buffered, format="PNG")
            img_bytes = buffered.getvalue()
            conn.send(json.dumps({'action': 'screenshot_data', 'data': base64.b64encode(img_bytes).decode()}).encode())
        except Exception as e:
            conn.send(json.dumps({'status': 'error', 'msg': str(e)}).encode())

    def handle_file_transfer(self, conn, msg):
        try:
            if msg.get('type') == 'send':
                file_path = msg.get('path')
                if os.path.exists(file_path):
                    with open(file_path, 'rb') as f:
                        data = f.read()
                    conn.send(json.dumps({'status': 'ok', 'action': 'file_received', 'data': base64.b64encode(data).decode()}).encode())
                else:
                    conn.send(json.dumps({'status': 'error', 'msg': 'File not found'}).encode())
            elif msg.get('type') == 'receive':
                file_data = base64.b64decode(msg.get('data'))
                save_path = os.path.join(os.path.expanduser('~'), 'Downloads', msg.get('name', 'transferred_file'))
                with open(save_path, 'wb') as f:
                    f.write(file_data)
                conn.send(json.dumps({'status': 'ok', 'msg': f'File saved to {save_path}'}).encode())
        except Exception as e:
            conn.send(json.dumps({'status': 'error', 'msg': str(e)}).encode())

    def show_troll_alert(self, title, message):
        def show():
            root = tk.Tk()
            root.withdraw()
            tk.messagebox.showerror(title, message)
            root.destroy()
        threading.Thread(target=show).start()

    def play_troll_sound(self):
        def play():
            try:
                if platform.system() == 'Windows':
                    subprocess.run(['powershell', '-Command', '[Console]::Beep(800, 200)'])
                else:
                    subprocess.run(['aplay', '/usr/share/sounds/alsa/Front_Center.wav'])
            except:
                pass
        threading.Thread(target=play).start()

    def show_troll_fullscreen(self):
        def show():
            root = tk.Tk()
            root.attributes('-fullscreen', True)
            root.configure(bg='black')
            label = tk.Label(root, text="SYSTEM CRASH!\n\nYour computer is about to explode!", font=('Arial', 36), fg='red', bg='black')
            label.pack(expand=True)
            root.after(5000, root.destroy)
            root.mainloop()
        threading.Thread(target=show).start()

    def troll_lock_screen(self):
        if platform.system() == 'Windows':
            subprocess.run(['rundll32.exe', 'user32.dll,LockWorkStation'])
        else:
            subprocess.run(['xdg-screensaver', 'lock'])

    def show_ransom_note(self):
        def show():
            root = tk.Tk()
            root.attributes('-fullscreen', True)
            root.configure(bg='black')
            label = tk.Label(root, text="😈 RANSOM NOTE 😈\n\nYour files have been encrypted!\n\nPay 1000 cookies or lose your data forever!\n\nPlease pay in the left corner.", font=('Arial', 24), fg='yellow', bg='black')
            label.pack(expand=True)
            root.after(10000, root.destroy)
            root.mainloop()
        threading.Thread(target=show).start()

    def typewriter_effect(self, text):
        def type_it():
            pyautogui.typewrite(text, interval=0.1)
        threading.Thread(target=type_it).start()

    def confetti_effect(self):
        def show_confetti():
            root = tk.Tk()
            root.attributes('-fullscreen', True)
            root.configure(bg='white')
            colors = ['red', 'blue', 'green', 'yellow', 'orange', 'purple', 'pink']
            for _ in range(100):
                x = root.winfo_screenwidth() // 2
                y = root.winfo_screenheight() // 2
                circle = tk.Canvas(root, width=10, height=10)
                circle.pack(expand=True)
                color = colors[len(colors) % 7]
                circle.create_oval(0, 0, 10, 10, fill=color, outline=color)
                circle.place(x=x + (len(colors) % 10) * 50, y=y + (len(colors) % 10) * 30)
                root.after(50, lambda c=circle, x=x, y=y, i=len(colors) % 10: c.place(x=x + i*50, y=y + i*30 + 10))
            root.after(3000, root.destroy)
            root.mainloop()
        threading.Thread(target=show_confetti).start()

    def troll_cursor(self):
        def move_cursor():
            for _ in range(10):
                x, y = pyautogui.position()
                pyautogui.moveTo(x + 50, y + 50)
                time.sleep(0.2)
        threading.Thread(target=move_cursor).start()

    def screen_blink(self):
        def blink():
            for _ in range(3):
                pyautogui.screenshot()
                time.sleep(0.1)
        threading.Thread(target=blink).start()

    def reverse_screen(self):
        def reverse():
            screenshot = pyautogui.screenshot()
            reversed_img = Image.open(io.BytesIO(base64.b64decode(base64.b64encode(bytes(screenshot.tobytes()))))).rotate(180)
            time.sleep(1)
        threading.Thread(target=reverse).start()

    def earthquake_effect(self):
        def shake():
            x, y = pyautogui.position()
            for _ in range(20):
                pyautogui.moveTo(x + 10, y + 10)
                time.sleep(0.1)
                pyautogui.moveTo(x - 10, y - 10)
                time.sleep(0.1)
        threading.Thread(target=shake).start()

if __name__ == '__main__':
    server = RemoteServer()
    server.start()