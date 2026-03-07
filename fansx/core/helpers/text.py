from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from fansx import OWNER_ID, bot, ubot, get_expired_date


class MSG:     
    def EXP_MSG_UBOT(X):
        return f"""
<blockquote><b>❏ Pemberitahuan</b>
<b>├ Akun : </b> <a href=tg://user?id={X.me.id}>{X.me.first_name} {X.me.last_name or ''}</a>
<b>├ ID : </b> <code>{X.me.id}</code>
<b>╰ Masa aktif telah habis</b></blockquote>
"""

    def START(message):
        return f"""
<blockquote>🍂 𝗡𝗮𝗶𝗹𝗼𝗻𝗴 ☇ 𝗨𝗯𝗼𝘁˚𝗦𝘆𝘀𝘁𝗲𝗺 𖣂
( 👀 ) 𝖧𝗈𝗅𝖺𝖺𝖺 𝖡𝗋𝗈𝗈𝗐
≫ 𝖶𝖾𝗅𝖼𝗈𝗆𝖾 𝖳𝗈 𝖭𝖺𝗂𝗅𝗈𝗇𝗀 𝖴𝗌𝖾𝗋𝖻𝗈𝗍
━━━━━━━━━━━━━━━━━━━━━━━━━⨳
𒑡 𝗡𝗔𝗜𝗟𝗢𝗡𝗚 𝗨𝗦𝗘𝗥𝗕𝗢𝗧
⬡ 𝖠𝗎𝗍𝗁𝗈𝗋 : @ZeroneOfficial
⬡ 𝖵𝖾𝗋𝗌𝗂𝗈𝗇 : 𝟤.𝟢
⬡ 𝖱𝗎𝗇𝗍𝗂𝗆𝖾 : 𝟣𝟢𝟢 𝖩𝖺𝗆
━━━━━━━━━━━━━━━━━━━━━━━━━⨳
𒑡 𝗙𝗜𝗧𝗨𝗥 𝗙𝗥𝗘𝗘 𝗨𝗕𝗢𝗧 𝗡𝗔𝗜𝗟𝗢𝗡𝗚
▢ /freenailonguserbot
╰➤ 𝖥𝗂𝗍𝗎𝗋 𝖥𝗋𝖾𝖾 𝖡𝗒 𝖴𝖻𝗈𝗍 Zerone
━━━━━━━━━━━━━━━━━━━━━━━━━⨳
⨳ 𝖯𝗋𝖾𝗌𝗌 𝖳𝗁𝖾 𝖡𝗎𝗍𝗍𝗈𝗇 𝖡𝖾𝗅𝗈𝗐 𝖠𝖼𝖼𝗈𝗋𝖽𝗂𝗇𝗀 
𝖳𝗈 𝖸𝗈𝗎𝗋 𝖭𝖾𝖾𝖽𝗌!</blockquote>
""" 

    def TEXT_PAYMENT(harga, total, bulan):
        return f"""
<blockquote><b>🍂 sɪʟᴀʜᴋᴀɴ ᴍᴇʟᴀᴋᴜᴋᴀɴ ᴘᴇᴍʙᴀʏᴀʀᴀɴ ᴛᴇʀʟᴇʙɪʜ ᴅᴀʜᴜʟᴜ</b>

<b>🎟️ ʜᴀʀɢᴀ ᴜʙᴏᴛ ᴘᴇʀʙᴜʟᴀɴ: {harga}.000</b>

<b>💳 ᴍᴏᴛᴏᴅᴇ ᴘᴇᴍʙᴀʏᴀʀᴀɴ:</b>
<b>├ 🌸 Qʀɪꜱ ᴀʟʟ ᴘᴀʏᴍᴇɴᴛ </b>
<b>├ 📝 ᴛᴏᴛᴀʟ ʜᴀʀɢᴀ: ʀᴘ {total}.000</b>
<b>╰ 📆 ᴛᴏᴛᴀʟ ʙᴜʟᴀɴ: {bulan}</b> 

🎀 ᴏᴡɴᴇʀ ʙᴏᴛ : <a href=tg://openmessage?user_id={OWNER_ID}>@ZeroneOfficial</a> 

<b>🛍 ᴋʟɪᴋ ᴛᴏᴍʙᴏʟ ᴋᴏɴꜰɪʀᴍᴀsɪ ᴜɴᴛᴜᴋ ᴋɪʀɪᴍ ʙᴜᴋᴛɪ ᴘᴇᴍʙᴀʏᴀʀᴀɴ ᴀɴᴅᴀ</b></blockquote>
"""

    async def UBOT(count):
        return f"""
<blockquote><b>╭〢zerone-userbot</b> <code>{int(count) + 1}/{len(ubot._ubot)}</code>
<b>├〢 ᴀᴄᴄᴏᴜɴᴛ </b> <a href=tg://user?id={ubot._ubot[int(count)].me.id}>{ubot._ubot[int(count)].me.first_name} {ubot._ubot[int(count)].me.last_name or ''}</a> 
<b>╰〢ᴜsᴇʀ ɪᴅ </b> <code>{ubot._ubot[int(count)].me.id}</code></blockquote>
"""

    def POLICY():
        return """ <blockquote><b>ᴊɪᴋᴀ ᴀᴅᴀ ᴋᴇɴᴅᴀʟᴀ sɪʟᴀʜᴋᴀɴ ʜᴜʙᴜɴɢɪ  <a href=tg://openmessage?user_id={OWNER_ID}>@ZeroneOfficial</a></b></blockquote>
"""
