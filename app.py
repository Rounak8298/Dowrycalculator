import streamlit as st

def expected_dowry_calculator():
    st.title("💍 Expected Dowry Calculator ")


    # User Inputs
    education = st.selectbox("Groom's Education Level", ["Bachelors", "Masters", "PhD"])
    salary = st.number_input("Monthly Salary (INR)", min_value=0, step=1000)
    caste = st.selectbox("Caste (Simulation only)", ["General", "OBC", "SC", "ST"])
    location = st.selectbox("Location", ["Metro", "Tier-1", "Tier-2", "Village"])
    looks = st.slider("Groom's Looks (1-10)", 1, 10, 5)
    land = st.number_input("Land Holdings (Acres)", min_value=0, step=1)
    assets = st.number_input("Total Assets Value (INR)", min_value=0, step=50000)
    reputation = st.slider("Reputation/Perceived Value (1-10)", 1, 10, 5)

    if st.button("Calculate Expected Dowry"):
        dowry = 0

        # Education factor
        if education.lower() == "bachelors":
            dowry += 200000
        elif education.lower() == "masters":
            dowry += 500000
        elif education.lower() == "phd":
            dowry += 1000000

        # Salary factor
        dowry += salary * 12

        # Caste factor
        if caste.lower() == "general":
            dowry += 200000
        elif caste.lower() == "obc":
            dowry += 100000
        elif caste.lower() in ["sc", "st"]:
            dowry += 50000

        # Location factor
        if location.lower() == "metro":
            dowry += 500000
        elif location.lower() == "tier-1":
            dowry += 300000
        elif location.lower() == "tier-2":
            dowry += 150000
        else:
            dowry += 50000

        # Looks factor
        dowry += looks * 20000

        # Land factor
        dowry += land * 100000

        # Assets factor
        dowry += int(assets * 0.2)

        # Reputation factor
        dowry += reputation * 50000

        st.success(f"✨ The Expected Dowry (for fun) is: ₹{dowry:,}")

# Run app
if __name__ == "__main__":
    expected_dowry_calculator()
