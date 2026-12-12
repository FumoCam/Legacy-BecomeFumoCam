from asyncio import sleep as async_sleep

from actions import ACFG, CFG
from utilities import check_active, log, log_process


async def click_sit_button():
    log_process("Standing up" if CFG.sitting_status else "Sitting down")
    await check_active()

    need_zoom_adjust = False
    if CFG.zoom_level < CFG.zoom_ui_min:
        ACFG.zoom("o", CFG.zoom_out_ui)
        need_zoom_adjust = True

    try:
        ratio_x, ratio_y = CFG.sit_button_position
        x = round(CFG.screen_res.width * ratio_x)
        y = round(CFG.screen_res.height * ratio_y)
        ACFG.moveMouseAbsolute(x=x, y=y)
        ACFG.left_click()
        await async_sleep(0.25)
        ACFG.resetMouse()
        CFG.sitting_status = not CFG.sitting_status
    except Exception:
        log("Could not find sit button on screen?")
        await async_sleep(5)
        log("")

    if need_zoom_adjust:
        ACFG.zoom("i", CFG.zoom_out_ui_cv)
    log_process("")


async def click_taunt_button():
    log_process("Clicking taunt/emote button")
    await check_active()

    need_zoom_adjust = False
    if CFG.zoom_level < CFG.zoom_ui_min:
        ACFG.zoom("o", CFG.zoom_out_ui)
        need_zoom_adjust = True

    ratio_x, ratio_y = CFG.taunt_button_position
    x = round(CFG.screen_res.width * ratio_x)
    y = round(CFG.screen_res.height * ratio_y)
    ACFG.moveMouseAbsolute(x=x, y=y)
    ACFG.left_click()
    await async_sleep(0.25)
    ACFG.resetMouse()

    if need_zoom_adjust:
        ACFG.zoom("i", CFG.zoom_out_ui_cv)
    log_process("")


async def click_backpack_button():
    log_process(f"{'Closing' if CFG.backpack_open else 'Opening'} backpack")
    await check_active()

    need_zoom_adjust = False
    if CFG.zoom_level < CFG.zoom_ui_min:
        ACFG.zoom("o", CFG.zoom_out_ui)
        need_zoom_adjust = True

    try:
        ratio_x, ratio_y = CFG.backpack_button_position
        x = round(CFG.screen_res.width * ratio_x)
        y = round(CFG.screen_res.height * ratio_y)
        ACFG.moveMouseAbsolute(x=x, y=y)
        ACFG.left_click()
        await async_sleep(0.25)
        ACFG.resetMouse()
        CFG.backpack_open = not CFG.backpack_open
    except Exception:
        log("Could not find backpack button on screen?")
        await async_sleep(5)
        log("")

    if need_zoom_adjust:
        ACFG.zoom("i", CFG.zoom_out_ui_cv)
    log_process("")

async def toggle_chat(roblox_active=False):
    """Hides the new chat. New roblox chat gets in the way of inventory"""
    log_process(f"{'Hiding' if CFG.chat_hidden else 'Un-hiding'} chat")
    if not roblox_active:
        await check_active()

    ACFG.moveMouseAbsolute(x=CFG.chat_button_position.x_raw, y=CFG.chat_button_position.y_raw)
    ACFG.left_click()
    CFG.chat_hidden = not CFG.chat_hidden

async def click_item(item_number: int):
    await check_active()
    await toggle_chat(roblox_active=True)
    log_process(f"Clicking item #{item_number}")



    item_x = int(
        CFG.screen_res.width * CFG.backpack_item_positions[item_number]["x"]
    )
    item_y = int(
        CFG.screen_res.height * CFG.backpack_item_positions[item_number]["y"]
    )
    ACFG.moveMouseAbsolute(x=item_x, y=item_y)
    ACFG.left_click()
    CFG.backpack_open = False
    await toggle_chat(roblox_active=True)
