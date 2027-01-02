"""
Year-wise movie search for DreamXBotz Auto Filter Bot.

Users can send /year to choose a release year. The bot searches indexed
file names/captions for that year and displays matching files.
"""
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from database.ia_filterdb import get_search_results
from utils import get_size, clean_filename

# Years shown in the picker. Keep this range updated as new years arrive.
LATEST_YEAR = 2026
EARLIEST_YEAR = 1950
RESULT_LIMIT = 50


@Client.on_message(filters.command("year") & (filters.private | filters.group))
async def year_menu(client, message):
    """Show a year picker."""
    rows = []
    current = LATEST_YEAR
    while current >= EARLIEST_YEAR:
        row = []
        for year in range(current, max(current - 3, EARLIEST_YEAR - 1), -1):
            row.append(
                InlineKeyboardButton(
                    str(year),
                    callback_data=f"year_filter:{year}"
                )
            )
        rows.append(row)
        current -= 3

    rows.append([
        InlineKeyboardButton("❌ Close", callback_data="year_filter:close")
    ])
    await message.reply_text(
        "🎬 **Browse Movies by Release Year**\n\nChoose a year:",
        reply_markup=InlineKeyboardMarkup(rows)
    )


@Client.on_callback_query(filters.regex(r"^year_filter:"))
async def year_filter_callback(client, query):
    """Search indexed files for the selected year."""
    value = query.data.split(":", 1)[1]

    if value == "close":
        await query.message.delete()
        await query.answer()
        return

    if value == "menu":
        rows = []
        current = LATEST_YEAR
        while current >= EARLIEST_YEAR:
            row = []
            for year in range(current, max(current - 3, EARLIEST_YEAR - 1), -1):
                row.append(InlineKeyboardButton(str(year), callback_data=f"year_filter:{year}"))
            rows.append(row)
            current -= 3
        rows.append([InlineKeyboardButton("❌ Close", callback_data="year_filter:close")])
        await query.message.edit_text(
            "🎬 **Browse Movies by Release Year**\\n\\nChoose a year:",
            reply_markup=InlineKeyboardMarkup(rows)
        )
        await query.answer()
        return

    year = value
    await query.answer(f"Searching {year}...")

    files, next_offset, total = await get_search_results(
        chat_id=query.message.chat.id,
        query=year,
        max_results=RESULT_LIMIT,
        offset=0,
        filter=True
    )

    if not files:
        await query.message.edit_text(
            f"😔 No indexed files found for **{year}**."
        )
        return

    buttons = []
    for file in files:
        buttons.append([
            InlineKeyboardButton(
                text=f"📁 {get_size(file.file_size)} | {clean_filename(file.file_name)}",
                callback_data=f"file#{file.file_id}"
            )
        ])

    buttons.append([
        InlineKeyboardButton("🔙 Choose another year", callback_data="year_filter:menu")
    ])

    # The callback_data "menu" is handled here without a new message.
    await query.message.edit_text(
        f"🎬 **Movies from {year}**\n"
        f"Found: **{total}** file(s)\n\n"
        "Select a file below:",
        reply_markup=InlineKeyboardMarkup(buttons)
    )
"""
Year-wise movie search for DreamXBotz Auto Filter Bot.

Users can send /year to choose a release year. The bot searches indexed
file names/captions for that year and displays matching files.
"""
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from database.ia_filterdb import get_search_results
from utils import get_size, clean_filename

# Years shown in the picker. Keep this range updated as new years arrive.
LATEST_YEAR = 2026
EARLIEST_YEAR = 1950
RESULT_LIMIT = 50


@Client.on_message(filters.command("year") & (filters.private | filters.group))
async def year_menu(client, message):
    """Show a year picker."""
    rows = []
    current = LATEST_YEAR
    while current >= EARLIEST_YEAR:
        row = []
        for year in range(current, max(current - 3, EARLIEST_YEAR - 1), -1):
            row.append(
                InlineKeyboardButton(
                    str(year),
                    callback_data=f"year_filter:{year}"
                )
            )
        rows.append(row)
        current -= 3

    rows.append([
        InlineKeyboardButton("❌ Close", callback_data="year_filter:close")
    ])
    await message.reply_text(
        "🎬 **Browse Movies by Release Year**\n\nChoose a year:",
        reply_markup=InlineKeyboardMarkup(rows)
    )


@Client.on_callback_query(filters.regex(r"^year_filter:"))
async def year_filter_callback(client, query):
    """Search indexed files for the selected year."""
    value = query.data.split(":", 1)[1]

    if value == "close":
        await query.message.delete()
        await query.answer()
        return

    if value == "menu":
        rows = []
        current = LATEST_YEAR
        while current >= EARLIEST_YEAR:
            row = []
            for year in range(current, max(current - 3, EARLIEST_YEAR - 1), -1):
                row.append(InlineKeyboardButton(str(year), callback_data=f"year_filter:{year}"))
            rows.append(row)
            current -= 3
        rows.append([InlineKeyboardButton("❌ Close", callback_data="year_filter:close")])
        await query.message.edit_text(
            "🎬 **Browse Movies by Release Year**\\n\\nChoose a year:",
            reply_markup=InlineKeyboardMarkup(rows)
        )
        await query.answer()
        return

    year = value
    await query.answer(f"Searching {year}...")

    files, next_offset, total = await get_search_results(
        chat_id=query.message.chat.id,
        query=year,
        max_results=RESULT_LIMIT,
        offset=0,
        filter=True
    )

    if not files:
        await query.message.edit_text(
            f"😔 No indexed files found for **{year}**."
        )
        return

    buttons = []
    for file in files:
        buttons.append([
            InlineKeyboardButton(
                text=f"📁 {get_size(file.file_size)} | {clean_filename(file.file_name)}",
                callback_data=f"file#{file.file_id}"
            )
        ])

    buttons.append([
        InlineKeyboardButton("🔙 Choose another year", callback_data="year_filter:menu")
    ])

    # The callback_data "menu" is handled here without a new message.
    await query.message.edit_text(
        f"🎬 **Movies from {year}**\n"
        f"Found: **{total}** file(s)\n\n"
        "Select a file below:",
        reply_markup=InlineKeyboardMarkup(buttons)
    )
    """
Year-wise movie search for DreamXBotz Auto Filter Bot.

Users can send /year to choose a release year. The bot searches indexed
file names/captions for that year and displays matching files.
"""
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from database.ia_filterdb import get_search_results
from utils import get_size, clean_filename

# Years shown in the picker. Keep this range updated as new years arrive.
LATEST_YEAR = 2026
EARLIEST_YEAR = 1950
RESULT_LIMIT = 50


@Client.on_message(filters.command("year") & (filters.private | filters.group))
async def year_menu(client, message):
    """Show a year picker."""
    rows = []
    current = LATEST_YEAR
    while current >= EARLIEST_YEAR:
        row = []
        for year in range(current, max(current - 3, EARLIEST_YEAR - 1), -1):
            row.append(
                InlineKeyboardButton(
                    str(year),
                    callback_data=f"year_filter:{year}"
                )
            )
        rows.append(row)
        current -= 3

    rows.append([
        InlineKeyboardButton("❌ Close", callback_data="year_filter:close")
    ])
    await message.reply_text(
        "🎬 **Browse Movies by Release Year**\n\nChoose a year:",
        reply_markup=InlineKeyboardMarkup(rows)
    )


@Client.on_callback_query(filters.regex(r"^year_filter:"))
async def year_filter_callback(client, query):
    """Search indexed files for the selected year."""
    value = query.data.split(":", 1)[1]

    if value == "close":
        await query.message.delete()
        await query.answer()
        return

    if value == "menu":
        rows = []
        current = LATEST_YEAR
        while current >= EARLIEST_YEAR:
            row = []
            for year in range(current, max(current - 3, EARLIEST_YEAR - 1), -1):
                row.append(InlineKeyboardButton(str(year), callback_data=f"year_filter:{year}"))
            rows.append(row)
            current -= 3
        rows.append([InlineKeyboardButton("❌ Close", callback_data="year_filter:close")])
        await query.message.edit_text(
            "🎬 **Browse Movies by Release Year**\\n\\nChoose a year:",
            reply_markup=InlineKeyboardMarkup(rows)
        )
        await query.answer()
        return

    year = value
    await query.answer(f"Searching {year}...")

    files, next_offset, total = await get_search_results(
        chat_id=query.message.chat.id,
        query=year,
        max_results=RESULT_LIMIT,
        offset=0,
        filter=True
    )

    if not files:
        await query.message.edit_text(
            f"😔 No indexed files found for **{year}**."
        )
        return

    buttons = []
    for file in files:
        buttons.append([
            InlineKeyboardButton(
                text=f"📁 {get_size(file.file_size)} | {clean_filename(file.file_name)}",
                callback_data=f"file#{file.file_id}"
            )
        ])

    buttons.append([
        InlineKeyboardButton("🔙 Choose another year", callback_data="year_filter:menu")
    ])

    # The callback_data "menu" is handled here without a new message.
    await query.message.edit_text(
        f"🎬 **Movies from {year}**\n"
        f"Found: **{total}** file(s)\n\n"
        "Select a file below:",
        reply_markup=InlineKeyboardMarkup(buttons)
    )
    
