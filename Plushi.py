import streamlit as st
import base64
import warnings
import webbrowser

# Подавляем предупреждения (опционально)
warnings.filterwarnings('ignore')

# Настройки страницы
st.set_page_config(
    page_title="Плюшевый магазин",
    layout="wide",
    page_icon="🧸"
)

# Инициализация состояния сессии
if 'cart' not in st.session_state:
    st.session_state.cart = {}
if 'total' not in st.session_state:
    st.session_state.total = 0
if 'page' not in st.session_state:
    st.session_state.page = 0
if 'paid' not in st.session_state:
    st.session_state.paid = False

# Данные об игрушках (ЗАМЕНИТЕ ПУТИ НА ВАШИ ФАЙЛЫ!)
toys = [
    {"id": 1, "name": "Асмодей-плюшка", "price": 2200, "image": "Asmi.jpg"},
    {"id": 2, "name": "Маммон-плюшка", "price": 2100, "image": "Mammon.jpg"},
    {"id": 3, "name": "Левиафан-плюшка", "price": 1900, "image": "Levi.jpg"},
    {"id": 4, "name": "Сат-плюшка", "price": 1800, "image": "Sat.png"},
    {"id": 5, "name": "Бельфегор-плюшка", "price": 1950, "image": "Gor.png"},
    {"id": 6, "name": "Вельзевул-плюшка", "price": 1850, "image": "Beel.png"},
    {"id": 7, "name": "Люцифер-плюшка", "price": 2650, "image": "Luc.png"}
]


def display_image(image_path):
    """Пытаемся загрузить и отобразить изображение"""
    try:
        with open(image_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return None
    except Exception:
        return None


# Основной интерфейс
st.title("🧸 Магазин плюшевых игрушек")
st.markdown("---")

# Если оплата прошла, показываем сообщение
if st.session_state.paid:
    st.success("✅ Оплата успешно завершена! Спасибо за покупку!")
    st.balloons()

    if st.button("🔄 Сделать новый заказ"):
        st.session_state.paid = False
        st.session_state.cart = {}
        st.session_state.total = 0
        st.rerun()

    st.stop()

# Пагинация
items_per_page = 3
total_pages = (len(toys) + items_per_page - 1) // items_per_page

# Отображение текущей страницы с игрушками
start_idx = st.session_state.page * items_per_page
current_toys = toys[start_idx:start_idx + items_per_page]

# Создаем 3 колонки
cols = st.columns(3)

for i, toy in enumerate(current_toys):
    with cols[i]:
        # Название игрушки
        st.markdown(f"### {toy['name']}")

        # Изображение
        img_data = display_image(toy['image'])
        if img_data:
            st.markdown(
                f'<div style="text-align: center;">'
                f'<img src="data:image/jpeg;base64,{img_data}" width="200">'
                f'</div>',
                unsafe_allow_html=True
            )
        else:
            st.warning(f"Файл {toy['image']} не найден")
            st.markdown(f'<div style="text-align: center; font-size: 100px;">🧸</div>',
                        unsafe_allow_html=True)

        # Цена
        st.markdown(f"**Цена: {toy['price']:,} ₽**".replace(",", " "))

        # Кнопка заказа
        if st.button(f"🛒 В корзину", key=f"buy_{toy['id']}"):
            if toy['id'] in st.session_state.cart:
                st.session_state.cart[toy['id']]['quantity'] += 1
            else:
                st.session_state.cart[toy['id']] = {
                    'name': toy['name'],
                    'price': toy['price'],
                    'quantity': 1
                }
            st.session_state.total += toy['price']
            st.success(f"{toy['name']} добавлен в корзину!")
            st.rerun()

# Навигация между страницами
st.markdown("---")
nav_cols = st.columns([1, 2, 1])

with nav_cols[0]:
    if st.session_state.page > 0:
        if st.button("◀️ Предыдущие"):
            st.session_state.page -= 1
            st.rerun()

with nav_cols[1]:
    st.markdown(f"**Страница {st.session_state.page + 1} из {total_pages}**")

with nav_cols[2]:
    if st.session_state.page < total_pages - 1:
        if st.button("Следующие ▶️"):
            st.session_state.page += 1
            st.rerun()

st.markdown("---")

# БОКОВАЯ ПАНЕЛЬ - КОРЗИНА
with st.sidebar:
    st.title("🛒 Корзина")

    if st.session_state.cart:
        st.subheader("Ваши товары:")

        for item_id, item in st.session_state.cart.items():
            st.write(
                f"• {item['name']} - {item['price']:,} ₽ × {item['quantity']} = "
                f"{item['price'] * item['quantity']:,} ₽".replace(",", " ")
            )

        st.markdown("---")
        st.markdown(f"### Итого: {st.session_state.total:,} ₽".replace(",", " "))

        # Кнопка оплаты
        if st.button("💳 Перейти к оплате", type="primary", use_container_width=True):
            rickroll_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

            # Открываем рикролл в новой вкладке
            try:
                webbrowser.open_new_tab(rickroll_url)
                st.session_state.paid = True
                st.info("Открываю страницу оплаты...")
            except:
                # Если webbrowser не работает, показываем ссылку
                st.markdown(f"""
                ### Перенаправляем на оплату!

                [Нажмите здесь для перехода]({rickroll_url})
                """)
                st.session_state.paid = True

            st.rerun()
    else:
        st.info("Корзина пуста")

    # Кнопка очистки корзины
    if st.session_state.cart and not st.session_state.paid:
        if st.button("🗑️ Очистить корзину", use_container_width=True):
            st.session_state.cart = {}
            st.session_state.total = 0
            st.rerun()

# Запуск приложения
# streamlit run app.py