import streamlit as st
import re
import webbrowser

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "awaiting_medicine_choice" not in st.session_state:
    st.session_state.awaiting_medicine_choice = False
if "awaiting_age_for_vaccine" not in st.session_state:
    st.session_state.awaiting_age_for_vaccine = False
if "show_medicine_buttons" not in st.session_state:
    st.session_state.show_medicine_buttons = False

medicine_options = {
    "1mg": {"price": "₹32.9", "delivery": "by today", "url": "https://www.1mg.com/drugs/dolo-650-tablet-74467"},
    "netmeds": {"price": "₹30.84", "delivery": "1 day", "url": "https://www.netmeds.com/prescriptions/dolo-650mg-tablet-15-s"},
    "pharmeasy": {"price": "₹25.02", "delivery": "1 day", "url": "https://pharmeasy.in/online-medicine-order/dolo-650mg-strip-of-15-tablets-30860"},
}
outbreak_alerts = [
    "⚠️ Dengue cases rising in Delhi NCR. Use mosquito repellents & keep surroundings clean.",
    "⚠️ Seasonal flu spreading in Mumbai. Wear masks & wash hands frequently.",
]
vaccination_schedule = {
    "child": ["BCG", "Polio", "Hepatitis B", "MMR"],
    "adult": ["Tetanus booster (every 10 years)", "Flu shot (annual)", "COVID-19 booster"],
    "elderly": ["Pneumococcal vaccine", "Shingles vaccine"],
}
preventive_tips = [
    "🟢 Wash hands regularly with soap.",
    "🟢 Exercise 30 mins daily.",
    "🟢 Eat balanced diet (fruits & veggies).",
    "🟢 Get 7-8 hours of sleep.",
]
first_aid_tips = {
    "burn": "🔥 Burn: Cool with running water for 20 minutes. Do NOT apply ice.",
    "cut": "🩸 Cut: Wash with clean water, apply antiseptic, cover with bandage.",
    "bleeding": "🩸 Bleeding: Wash with clean water, apply antiseptic, cover with bandage.",
    "faint": "😵 Fainting: Lay person flat, raise legs slightly, loosen tight clothing.",
    "fracture": "🦴 Fracture: Keep limb still, support with splint, seek medical help.",
}

def get_bot_response(user_input):
    ui = user_input.lower().strip()
    if st.session_state.awaiting_age_for_vaccine:
        try:
            age = int(re.findall(r'\d+', ui)[0])
            st.session_state.awaiting_age_for_vaccine = False
            if age < 18:
                return ("💉 Vaccination Reminders for Children:\n" + ", ".join(vaccination_schedule["child"]))
            elif 18 <= age < 60:
                return ("💉 Vaccination Reminders for Adults:\n" + ", ".join(vaccination_schedule["adult"]))
            else:
                return ("💉 Vaccination Reminders for Elderly:\n" + ", ".join(vaccination_schedule["elderly"]))
        except:
            return "❓ Please enter a valid age (e.g., 25)."
    if st.session_state.awaiting_medicine_choice:
        for site in medicine_options:
            if site in ui:
                st.session_state.awaiting_medicine_choice = False
                st.session_state.show_medicine_buttons = False
                webbrowser.open(medicine_options[site]["url"])
                return f"💊 Redirecting you to {site.capitalize()} for order placement."
        return "Please choose one of the options: 1mg, NetMeds, or PharmEasy."
    if any(word in ui for word in ["hi", "hello", "hey", "namaste", "namaskar", "salaam"]):
        return "नमस्ते! 👋 Hello! I can talk in Hindi & English. How can I help you today?"
    if any(word in ui for word in ["thanks", "thank you", "dhanyavad", "shukriya"]):
        return "You're welcome! 😊 Glad I could help."
    if "fever" in ui or "bukhar" in ui:
        return ("It seems like you may have a fever 🤒. Stay hydrated and rest well.\n"
                "For emergencies, consult a doctor immediately.")
    if "cough" in ui or "khansi" in ui or "khasi" in ui:
        return ("Cough detected. Drink warm fluids, honey + ginger tea may help.\n"
                "If it persists >1 week, see a doctor.")
    if "home remedy" in ui or "home remedies" in ui:
        return ("✅ Home Remedy Suggestion:\n"
                "- Fever: Drink tulsi + ginger kadha.\n"
                "- Cough: Honey with warm water.\n"
                "- Cold: Steam inhalation with ajwain seeds.")
    if "ayurveda" in ui or "ayurvedic" in ui:
        return ("🌿 Ayurvedic Tip:\n"
                "- Fever: Giloy juice.\n"
                "- Indigestion: Triphala powder with warm water.\n"
                "- Immunity: Chyawanprash daily.")
    if "homeopathy" in ui or "homoeopathic" in ui:
        return ("⚪ Homeopathic Suggestion:\n"
                "- Fever: Belladonna 30.\n"
                "- Cough: Drosera 30.\n"
                "- Cold: Arsenicum Album 30.\n"
                "(Use only with doctor’s guidance).")
    if "doctor" in ui or "consult" in ui or "consult a doctor" in ui or "talk to doctor" in ui:
        webbrowser.open("https://www.practo.com/")
        return "👨‍⚕️ Redirecting you to Practo for doctor consultation."
    if "medicine" in ui or "tablet" in ui or "drug" in ui:
        st.session_state.awaiting_medicine_choice = True
        st.session_state.show_medicine_buttons = True
        comparison_text = "💊 Medicine availability & price comparison:\n"
        for site, info in medicine_options.items():
            comparison_text += f"- {site.capitalize()}: {info['price']} | Delivery: {info['delivery']}\n"
        comparison_text += "\nPlease type which one you prefer (1mg / NetMeds / PharmEasy)."
        return comparison_text
    if "outbreak" in ui or "alert" in ui or "disease" in ui:
        return "📢 Current Health Alerts:\n" + "\n".join(outbreak_alerts)
    if "vaccine" in ui or "vaccination" in ui or "reminder" in ui:
        st.session_state.awaiting_age_for_vaccine = True
        return "💉 Please tell me your age so I can suggest the right vaccination reminders."
    if "prevent" in ui or "healthy" in ui or "tips" in ui:
        return "🛡️ Preventive Healthcare Tips:\n" + "\n".join(preventive_tips)
    for condition, tip in first_aid_tips.items():
        if condition in ui:
            return f"⛑️ First Aid Suggestion:\n{tip}"
    if "first aid" in ui:
        tips_list = "\n".join([f"- {k.capitalize()}: {v}" for k, v in first_aid_tips.items()])
        return f"⛑️ First Aid Guide:\n{tips_list}"
    return ("I can assist with:\n- Symptoms (fever, cough, etc.)\n- Remedies (Home, Ayurveda, Homeopathy)\n"
            "- Doctor consultation\n- Medicine ordering & comparison\n- Outbreak alerts\n"
            "- Vaccination reminders\n- Preventive healthcare tips\n- First aid guidance")

st.title("Healthcare Chatbot 🤖")

for chat in st.session_state.chat_history:
    with st.chat_message(chat["role"]):
        st.markdown(chat["content"].replace("\n", "  \n"))

if st.session_state.show_medicine_buttons:
    st.markdown("**Select a pharmacy (click to open):**")
    cols = st.columns(len(medicine_options))
    for idx, (site, info) in enumerate(medicine_options.items()):
        cols[idx].markdown(f"<a href='{info['url']}' target='_blank'>{site.capitalize()} — {info['price']}</a>", unsafe_allow_html=True)
    st.markdown("---")

user_input = st.chat_input("Type a message... (e.g., fever, medicine, vaccine)")
if user_input:
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    response = get_bot_response(user_input)
    st.session_state.chat_history.append({"role": "assistant", "content": response})
    st.rerun()
