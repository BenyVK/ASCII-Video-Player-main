"""
BEST ASCII VIDEO PLAYER
Live playback only - Clean & Simple
Press C to go back to menu

Create By Benyamin Gharri (Benyamin.Gharri.ir)
"""

import cv2
import numpy as np
import os
import time
import sys

# Best character set for smooth gradients
ASCII_CHARS = " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczmwqpdbkhao*#MW&8%B@$"

class AsciiConverter:
    def __init__(self):
        self.width = 180  # perfect balance
        self.color = True
        self.cap = None
        
    def load(self, path):
        self.cap = cv2.VideoCapture(path)
        if not self.cap.isOpened():
            return False
        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        self.total = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        return True
    
    def convert_frame(self, frame):
        # resize with perfect ratio
        h, w = frame.shape[:2]
        new_h = int(h * self.width / w / 1.8)
        frame = cv2.resize(frame, (self.width, new_h), interpolation=cv2.INTER_LANCZOS4)
        
        # enhance quality
        frame = cv2.convertScaleAbs(frame, alpha=1.2, beta=10)
        
        if self.color:
            # color mode
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            result = []
            for y in range(new_h):
                line = ""
                for x in range(self.width):
                    idx = int(gray[y, x] / 255 * (len(ASCII_CHARS) - 1))
                    r, g, b = rgb[y, x]
                    line += f"\033[38;2;{r};{g};{b}m{ASCII_CHARS[idx]}"
                result.append(line + "\033[0m")
            return "\n".join(result)
        else:
            # bw mode
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            result = []
            for row in gray:
                line = "".join(ASCII_CHARS[int(p/255*(len(ASCII_CHARS)-1))] for p in row)
                result.append(line)
            return "\n".join(result)
    
    def play(self):
        sys.stdout.write("\033[?25l")
        
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        cnt = 0
        start = time.time()
        
        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    cnt = 0
                    start = time.time()
                    continue
                
                ascii_art = self.convert_frame(frame)

                os.system('cls' if os.name == 'nt' else 'clear')
                print(ascii_art)

                cnt += 1
                elapsed = time.time() - start
                fps = cnt / elapsed if elapsed > 0 else 0
                pct = (cnt % self.total) / self.total
                bar = "█" * int(50 * pct) + "░" * (50 - int(50 * pct))
                
                print(f"\n\033[33m[{bar}] {fps:.1f} fps\033[0m")
                print(f"\n\033[36m💡 Press 'C' to go back to menu\033[0m")

                target = cnt / self.fps
                if elapsed < target:
                    time.sleep(target - elapsed)

                try:
                    import msvcrt
                    if msvcrt.kbhit():
                        key = msvcrt.getch().decode('ascii', errors='ignore').lower()
                        if key == 'c':
                            break
                except:
                    pass
                    
        except KeyboardInterrupt:
            pass
        finally:
            sys.stdout.write("\033[?25h")
            print("\n\n\033[32m✓ Back to menu...\033[0m")
            time.sleep(1)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    conv = AsciiConverter()
    
    while True:
        clear_screen()
        
        print("""
╔════════════════════════════════════════╗
║       BEST ASCII VIDEO PLAYER          ║
║         Live Playback Only             ║
╚════════════════════════════════════════╝
        """)
        
        print("\n  📁 Load a video to start")
        print("  🎬 Watch in terminal with colors")
        print("  🔄 Press 'C' to return anytime\n")
        
        print("  ╔" + "═"*46 + "╗")
        print("  ║  [1]  LOAD VIDEO                             ║")
        print("  ║  [2]  PLAY (Terminal)                        ║")
        print("  ║  [3]  SETTINGS                               ║")
        print("  ║  [4]  EXIT                                   ║")
        print("  ╚" + "═"*46 + "╝")
        
        choice = input("\n  └─ Select option (1-4): ")
        
        if choice == "1":
            clear_screen()
            print("\n  ╔" + "═"*46 + "╗")
            print("  ║                  LOAD VIDEO                  ║")
            print("  ╚" + "═"*46 + "╝")
            path = input("\n  └─ Enter video path: ").strip('"')
            
            if conv.load(path):
                print(f"\n  ✓ Loaded successfully!")
                print(f"    ├─ Frames: {conv.total:,}")
                print(f"    └─ FPS: {conv.fps:.1f}")
            else:
                print(f"\n  ✗ Failed to load video!")
            
            input("\n  Press Enter to continue...")
        
        elif choice == "2":
            if conv.cap is None:
                clear_screen()
                print("\n  ⚠️ Load a video first!")
                input("\n  Press Enter to continue...")
            else:
                conv.play()
        
        elif choice == "3":
            clear_screen()
            print("\n  ╔" + "═"*46 + "╗")
            print("  ║           SETTINGS                ║")
            print("  ╚" + "═"*46 + "╝")
            print(f"\n  1. Width: {conv.width} (current)")
            print(f"  2. Color: {'ON' if conv.color else 'OFF'}")
            
            set_choice = input("\n  Select setting (1-2): ")
            
            if set_choice == "1":
                new_width = input(f"  New width (80-250, default {conv.width}): ")
                if new_width:
                    conv.width = int(new_width)
                print(f"  ✓ Width set to {conv.width}")
            elif set_choice == "2":
                conv.color = input("  Enable color? (y/n): ").lower() == 'y'
                print(f"  ✓ Color set to {'ON' if conv.color else 'OFF'}")
            
            input("\n  Press Enter to continue...")
        
        elif choice == "4":
            clear_screen()
            print("\n  👋 Goodbye!\n")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n  Goodbye!\n")
    except Exception as e:
        print(f"\n  ✗ Error: {e}")
        input("\n  Press Enter to exit...")