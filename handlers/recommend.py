from aiogram import Router
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from texts.content import FIND_Q1, FIND_Q2, FIND_RESULTS
from keyboards.main_kb import find_hobby_kb, find_time_kb, find_result_kb

router = Router()


class FindState(StatesGroup):
    choosing_hobby = State()
    choosing_time = State()


@router.callback_query(lambda c: c.data == "find_start")
async def cb_find_start(callback: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(FindState.choosing_hobby)
    await callback.message.answer(FIND_Q1, parse_mode="HTML", reply_markup=find_hobby_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data.startswith("find_hobby_"))
async def cb_find_hobby(callback: CallbackQuery, state: FSMContext) -> None:
    hobby = callback.data.replace("find_hobby_", "")
    await state.update_data(hobby=hobby)
    await state.set_state(FindState.choosing_time)
    await callback.message.edit_text(FIND_Q2, parse_mode="HTML", reply_markup=find_time_kb())
    await callback.answer()


@router.callback_query(lambda c: c.data.startswith("find_time_"))
async def cb_find_time(callback: CallbackQuery, state: FSMContext) -> None:
    time_pref = callback.data.replace("find_time_", "")
    data = await state.get_data()
    hobby = data.get("hobby", "cinema")
    await state.clear()

    result = FIND_RESULTS.get((hobby, time_pref), FIND_RESULTS[("cinema", "medium")])
    await callback.message.edit_text(result, parse_mode="HTML", reply_markup=find_result_kb())
    await callback.answer()
