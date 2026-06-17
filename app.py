print('''import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="AI Medicine Finder",
    layout="wide"
)

model = joblib.load("medicine_model.pkl")
data = pd.read_csv("medicine_stock.csv")

st.title("💊 AI Medicine Availability Finder")

menu = st.sidebar.selectbox(
    "Select Option",
    ["Search Medicine",
     "Stock Prediction",
     "Dashboard"]
)

# Search Medicine

if menu=="Search Medicine":

    medicine = st.text_input(
        "Enter Medicine Name"
    )

    if medicine:

        result = data[
            data["Medicine"]
            .str.lower()
            == medicine.lower()
        ]

        if len(result)>0:

            stock = int(result.iloc[0]["Stock"])

            st.success(
                f"Medicine Available : {stock} Units"
            )

            if stock<50:
                st.warning(
                    "Low Stock Alert"
                )

            # Display similar medicines by category
            similar = data[
                data["Category"] ==
                result.iloc[0]["Category"]
            ]

            st.write("Alternative Medicines")

            st.dataframe(
                similar[["Medicine","Stock"]]
            )

            # Additional stock check and download button
            if stock < 30:
                st.error(
                    "Restock Required Immediately"
                )

            csv = result.to_csv(index=False)

            st.download_button(
                "Download Report",
                csv,
                "report.csv"
            )

        else:
            st.error(
                "Medicine Not Found"
            )

# Stock Prediction

elif menu=="Stock Prediction":

    demand = st.slider(
        "Expected Demand",
        10,
        150,
        50
    )

    pred = model.predict([[demand]])

    st.subheader(
        f"Predicted Stock : {int(pred[0])}"
    )

# Dashboard

else:

    st.subheader("Medicine Dashboard")

    fig,ax = plt.subplots()

    ax.bar(
        data["Medicine"],
        data["Stock"]
    )

    plt.xticks(rotation=90)

    st.pyplot(fig)''')
print('''import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="AI Medicine Finder",
    layout="wide"
)

model = joblib.load("medicine_model.pkl")
data = pd.read_csv("medicine_stock.csv")

st.title("💊 AI Medicine Availability Finder")

menu = st.sidebar.selectbox(
    "Select Option",
    ["Search Medicine",
     "Stock Prediction",
     "Dashboard"]
)

# Search Medicine

if menu=="Search Medicine":

    medicine = st.text_input(
        "Enter Medicine Name"
    )

    if medicine:

        result = data[
            data["Medicine"]
            .str.lower()
            == medicine.lower()
        ]

        if len(result)>0:

            stock = int(result.iloc[0]["Stock"])

            st.success(
                f"Medicine Available : {stock} Units"
            )

            if stock<50:
                st.warning(
                    "Low Stock Alert"
                )

            # Display similar medicines by category
            similar = data[
                data["Category"] ==
                result.iloc[0]["Category"]
            ]

            st.write("Alternative Medicines")

            st.dataframe(
                similar[["Medicine","Stock"]]
            )

            # Additional stock check and download button
            if stock < 30:
                st.error(
                    "Restock Required Immediately"
                )

            csv = result.to_csv(index=False)

            st.download_button(
                "Download Report",
                csv,
                "report.csv"
            )

        else:
            st.error(
                "Medicine Not Found"
            )

# Stock Prediction

elif menu=="Stock Prediction":

    demand = st.slider(
        "Expected Demand",
        10,
        150,
        50
    )

    pred = model.predict([[demand]])

    st.subheader(
        f"Predicted Stock : {int(pred[0])}"
    )

# Dashboard

else:

    st.subheader("Medicine Dashboard")

    fig,ax = plt.subplots()

    ax.bar(
        data["Medicine"],
        data["Stock"]
    )

    plt.xticks(rotation=90)

    st.pyplot(fig)''')
