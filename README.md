<p align="center">
  <span style="background: linear-gradient(135deg, #0F9B0F 0%, #006C35 100%); color: #FFFFFF; font-weight: bold; font-size: 16px; padding: 7px 24px; border-radius: 20px; display: inline-block; box-shadow: 0 4px 12px rgba(0, 108, 53, 0.35); border: 1px solid #0F9B0F;">
    ☪️ بِسْمِ ٱللَّٰهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ ☪️
  </span>
</p>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=1,12,24&height=180&section=header&text=MRN%20Officialx%20Prime%20Bot&fontSize=40&fontAlignY=36&desc=High-Performance%20Telegram%20Media%20Indexing%20Bot&descAlignY=58&descAlign=50" width="100%" alt="Header Banner"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Kurigram-Latest-26A5E4?style=for-the-badge&logo=telegram&logoColor=white" alt="Kurigram">
  <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/MongoDB-Atlas-47A248?style=for-the-badge&logo=mongodb&logoColor=white" alt="MongoDB">
  <img src="https://img.shields.io/badge/License-AGPL%20v3-green?style=for-the-badge" alt="License">
</p>

<p align="center">
  <a href="https://t.me/+T5B4zp8-Wjg5MTU9">
    <img src="https://img.shields.io/badge/♻️%20Movie%20Group-Join-0088cc?style=for-the-badge&logo=telegram&logoColor=white" alt="Movie Group">
  </a>
  &nbsp;
  <a href="https://t.me/+lTO1v9u3v4FhODNl">
    <img src="https://img.shields.io/badge/💬%20Support%20Group-Join-24A1DE?style=for-the-badge&logo=telegram&logoColor=white" alt="Support Group">
  </a>
  &nbsp;
  <a href="https://t.me/Mrn_Officialx">
    <img src="https://img.shields.io/badge/📢%20Updates-Channel-FF8800?style=for-the-badge&logo=telegram&logoColor=white" alt="Updates">
  </a>
</p>

---

> [!WARNING]
> `info.py` contains private API keys. Keep this repository **private**. If it was ever public, change the keys.

## 📌 Features Overview

| 🚀 Core Engine | 🛡️ Security & Access | 💎 Management & Perks |
| :--- | :--- | :--- |
| ⚡ **Auto-Filter Engine** (Instant search results) | 🔐 **Force-Subscription** (Join Request & Public) | 💎 **Premium Membership** (Stars / UPI / Premium Emoji) |
| 🗄️ **Multi-DB Failover** (MongoDB scalable cluster) | 🛡️ **2-Step Verification** (Every 12 hours) | ⚙️ **Group Control** (Captions, IMDb & settings) |
| 🔍 **Smart Spell Check** (Fuzzy misspelled queries) | 🚫 **User & Chat Moderation** (Ban / Unban tools) | 📢 **Mass Broadcast** (Users & connected groups) |

---

> [!TIP]
> ### 📂 Seamless 3-Step File Indexing
> 1. **Grant Permissions**: Add your bot as an **Administrator** in your file channel with delete & invite permissions.
> 2. **Auto-Discovery**: Any new file posted to the channel is automatically indexed into MongoDB in real-time.
> 3. **Manual Batch Indexing**: Forward existing files or send post message links directly to the bot in PM.

---

## ⚙️ Configuration

Defaults live in `info.py`. An environment variable with the same name **overrides** the value in `info.py`.

| What | Where |
| :--- | :--- |
| `BOT_TOKEN`, `DATABASE_URI` | Hosting environment variables (**required, no default**) |
| API ID and hash, admins, channels, links | `info.py` |
| Shortener and TMDB keys | `info.py` |
| Images, UPI ID, QR code, Stars plans | `info.py` |
| Messages, captions, premium offer text | `Script.py` |

`DATABASE_URI` format (replace the password, without `< >`):

```
mongodb+srv://USERNAME:PASSWORD@CLUSTER.mongodb.net/
```

In MongoDB Atlas, allow your hosting IP under **Network Access**. `.env.example` is a template; `bot.py` does not read a `.env` file by itself.

---

## 🚀 Deployment

### Docker
```bash
cp .env.example .env      # fill BOT_TOKEN and DATABASE_URI
docker build -t mrn-prime-bot .
docker run --env-file .env -p 8080:8080 mrn-prime-bot
```

### Koyeb / Render
1. Push the code to a **private** GitHub repository.
2. Create a Web Service using the `Dockerfile`.
3. Add `BOT_TOKEN` and `DATABASE_URI`. Set `FQDN` to your app domain (without `https://`).
4. Expose port `8080` and deploy.

### Local / VPS
```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
export BOT_TOKEN="your_bot_token"
export DATABASE_URI="your_mongodb_uri"
python3 bot.py
```

---

## ✅ After the first start

1. Make the bot an **admin** in the file, log, force subscribe and update channels, and in your groups.
2. Send `/start`, post a file in a file channel, then search for it.
3. For premium emoji, the bot owner account (in BotFather) needs Telegram Premium. Forward a post containing your premium emoji to the bot from an admin account, then check `/emoji`.

---

## 🎮 Commands

### Users
| Command | Use |
| :--- | :--- |
| `/start` | Open the main menu |
| `/plan`, `/myplan` | See plans or your active plan |
| `/redeem <code>` | Redeem a premium code |
| `/id`, `/info` | Get IDs and user info |

### Group admins
| Command | Use |
| :--- | :--- |
| `/settings`, `/details` | Change or view group settings |
| `/set_shortner`, `/set_shortner_2` | Set 1st and 2nd shortener |
| `/set_tutorial`, `/set_tutorial_2` | Set verification tutorial links |
| `/set_time <seconds>` | Verification gap (default `43200` = 12 hours) |
| `/set_log_channel` | Set verification log channel |
| `/set_fsub`, `/remove_fsub` | Manage group force subscribe |

### Bot admins
| Command | Use |
| :--- | :--- |
| `/stats`, `/users`, `/chats` | Statistics and lists |
| `/broadcast`, `/grp_broadcast` | Broadcast messages |
| `/ban`, `/unban` | Manage users |
| `/add_premium`, `/remove_premium`, `/premium_users` | Manage premium |
| `/maintenance`, `/restart`, `/logs` | Bot control |
| `/delete`, `/deleteall` | Delete indexed files (`/deleteall` removes everything) |
| `/emoji`, `/emojion`, `/emojioff`, `/emojibtn on\|off` | Premium emoji status and switches |
| `/setemoji`, `/delemoji`, `/emojipack` | Manage premium emoji |

---

## 📜 License & Credits

Licensed under the [GNU AGPL v3](LICENSE). Based on [DreamXBotz Auto Filter Bot](https://github.com/DreamXBotz/Auto_Filter_Bot).

Thanks to the original project's contributors: [Anonymous](https://t.me/BeingXAnonymous), [Zishan](https://t.me/IM_JISSHU), [Bharath](https://t.me/Bharath_boy), the [DreamXBotz](https://t.me/dreamxbotz) community and its [support group](https://t.me/Deendayal_Support_Group).

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=1,12,24&height=100&section=footer" width="100%" alt="Footer Banner"/>
</p>
