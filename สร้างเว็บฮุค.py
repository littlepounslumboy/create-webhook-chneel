import asyncio
import aiohttp
import base64
from colorama import init, Fore, Style
import os
import sys
import platform

# ================== INIT ==================
init(autoreset=True)

# ================== SOUND ==================
def play_sound():
    try:
        if platform.system() == "Windows":
            import winsound
            winsound.MessageBeep()
        else:
            # สำหรับ Linux / Termux / Mac
            print("\a", end="")  # เสียงเบลล์
            sys.stdout.flush()
    except:
        pass

# ================== CLEAR FUNCTION ==================
def clear():
    os.system("cls" if os.name == "nt" else "clear")

# ================== CREATE WEBHOOK ==================
async def create_webhook(token, channel_id, name="MyWebhook", avatar_url=None):
    url = f"https://discord.com/api/v10/channels/{channel_id}/webhooks"
    headers = {
        "Authorization": token,
        "Content-Type": "application/json"
    }

    payload = {"name": name}
    
    # ถ้ามี avatar ให้แปลงเป็น base64
    if avatar_url:
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(avatar_url) as r:
                    if r.status == 200:
                        img_bytes = await r.read()
                        b64_avatar = base64.b64encode(img_bytes).decode()
                        payload["avatar"] = f"data:image/png;base64,{b64_avatar}"
                    else:
                        print(Fore.YELLOW + "[WARN] ไม่สามารถดึงรูปได้, ใช้ default avatar แทน")
        except Exception as e:
            print(Fore.RED + f"[ERROR] โหลดรูปไม่สำเร็จ: {e}")

    async with aiohttp.ClientSession() as session:
        async with session.post(url, json=payload, headers=headers) as res:
            if res.status in (200, 201):
                data = await res.json()
                webhook_url = f"https://discord.com/api/webhooks/{data['id']}/{data['token']}"
                print(Fore.GREEN + f"\n[INFO] Webhook created successfully!\n{Fore.CYAN}{webhook_url}\n")
                play_sound()
                return webhook_url
            else:
                print(Fore.RED + f"[ERROR] Failed to create webhook (status {res.status})")
                return None

# ================== MAIN ==================
async def main():
    clear()
    print(Fore.MAGENTA + "=== Discord Webhook Creator ===\n")

    token = input(Fore.CYAN + "INPUT TOKEN > " + Style.RESET_ALL)
    channel_id = input(Fore.CYAN + "INPUT CHANNEL ID > " + Style.RESET_ALL)
    
    # ถามเปลี่ยนชื่อ webhook
    change_name = input(Fore.YELLOW + "Do you want to change webhook name? (y/n) > " + Style.RESET_ALL).lower()
    name = "MyWebhook"
    if change_name == "y":
        name = input(Fore.CYAN + "Enter webhook name > " + Style.RESET_ALL)

    # ถามใส่รูป webhook
    add_avatar = input(Fore.YELLOW + "Do you want to add an avatar? (y/n) > " + Style.RESET_ALL).lower()
    avatar_url = None
    if add_avatar == "y":
        avatar_url = input(Fore.CYAN + "Enter image URL > " + Style.RESET_ALL)

    await create_webhook(token, channel_id, name, avatar_url)

if __name__ == "__main__":
    asyncio.run(main())
