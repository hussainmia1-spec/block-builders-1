# pip install streamlit web3 streamlit-js-eval

import streamlit as st
from web3 import Web3
from streamlit_js_eval import streamlit_js_eval

# ================= CONFIG =================
RPC_URL = "https://ethereum-sepolia-rpc.publicnode.com"
SEPOLIA_CHAIN_ID = "0xaa36a7"
CONTRACT_ADDRESS = "0x2e6E5c4040Ed0D8aDdaAf39bc8dc8924d3CC9226"

CONTRACT_ABI = [
    {"inputs":[{"internalType":"address","name":"_tech","type":"address"},{"internalType":"string","name":"_name","type":"string"}],"name":"addTechnician","outputs":[],"stateMutability":"nonpayable","type":"function"},
    {"inputs":[{"internalType":"uint256","name":"_id","type":"uint256"},{"internalType":"address","name":"_tech","type":"address"}],"name":"assignTechnician","outputs":[],"stateMutability":"nonpayable","type":"function"},
    {"inputs":[{"internalType":"string","name":"_description","type":"string"}],"name":"logComplaint","outputs":[],"stateMutability":"nonpayable","type":"function"},
    {"inputs":[],"name":"admin","outputs":[{"internalType":"address","type":"address"}],"stateMutability":"view","type":"function"},
    {"inputs":[],"name":"complaintCounter","outputs":[{"internalType":"uint256","type":"uint256"}],"stateMutability":"view","type":"function"},
    {"inputs":[{"internalType":"uint256","type":"uint256"}],"name":"complaints","outputs":[{"internalType":"string","type":"string"},{"internalType":"address","type":"address"},{"internalType":"address","type":"address"},{"internalType":"uint8","type":"uint8"}],"stateMutability":"view","type":"function"},
    {"inputs":[{"internalType":"address","name":"_addr","type":"address"}],"name":"isTechnician","outputs":[{"internalType":"bool","type":"bool"}],"stateMutability":"view","type":"function"},
    {"inputs":[{"internalType":"address","type":"address"}],"name":"technicians","outputs":[{"internalType":"string","type":"string"},{"internalType":"bool","type":"bool"}],"stateMutability":"view","type":"function"},
    {"inputs":[],"stateMutability":"nonpayable","type":"constructor"},
    {"anonymous":False,"inputs":[{"indexed":False,"internalType":"uint256","name":"complaintId","type":"uint256"},{"indexed":False,"internalType":"string","name":"description","type":"string"},{"indexed":False,"internalType":"address","name":"client","type":"address"}],"name":"ComplaintLogged","type":"event"},
    {"anonymous":False,"inputs":[{"indexed":False,"internalType":"uint256","name":"complaintId","type":"uint256"},{"indexed":False,"internalType":"uint8","name":"status","type":"uint8"}],"name":"ComplaintUpdated","type":"event"},
    {"anonymous":False,"inputs":[{"indexed":False,"internalType":"uint256","name":"complaintId","type":"uint256"},{"indexed":False,"internalType":"address","name":"technician","type":"address"}],"name":"TechnicianAssigned","type":"event"},
    {"inputs":[{"internalType":"uint256","name":"_id","type":"uint256"},{"internalType":"uint8","name":"_status","type":"uint8"}],"name":"updateComplaintStatus","outputs":[],"stateMutability":"nonpayable","type":"function"},
    {"inputs":[{"internalType":"uint256","name":"_id","type":"uint256"},{"internalType":"uint256","name":"_price","type":"uint256"}],"name":"setJobPrice","outputs":[],"stateMutability":"nonpayable","type":"function"},
    {"inputs":[{"internalType":"uint256","name":"_id","type":"uint256"}],"name":"acceptContract","outputs":[],"stateMutability":"nonpayable","type":"function"},
    {"inputs":[{"internalType":"uint256","name":"_id","type":"uint256"}],"name":"getJobPrice","outputs":[{"internalType":"uint256","type":"uint256"}],"stateMutability":"view","type":"function"},
    {"inputs":[{"internalType":"uint256","name":"_id","type":"uint256"}],"name":"isContractAccepted","outputs":[{"internalType":"bool","type":"bool"}],"stateMutability":"view","type":"function"}
]

APP_NAME = "Block Builders"
TAGLINE = "Transparent Power Restoration"
DESCRIPTION = "Track outages, assign technicians, and monitor repair progress in real time."
LOGO_PATH = "logo.png"

STATUS_LABELS = {
    0: "Open",
    1: "Assigned",
    2: "In Progress",
    3: "Resolved"
}

# ================= BLACK + BLUE THEME CSS =================
st.markdown("""
<style>
.stApp {
        background-color: #0a0a0a;
        color: #f5f5f5;
    }
.stSidebar {
        background-color: #121212;
        border-right: 1px solid #00a8ff;
    }
    h1, h2, h3 {
        color: #00a8ff!important;
    }
    h4, h5, h6, p, label, div {
        color: #f5f5f5!important;
    }
/* Input fields */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stNumberInput > div > div > input {
        background-color: #1e1e1e;
        color: #e0e0e0!important;
        border: 1px solid #00a8ff;
    }
/* Selectbox main field */
.stSelectbox > div > div > select,
.stSelectbox > div > div > div {
        background-color: #1e1e1e;
        color: #e0e0e0!important;
        border: 1px solid #00a8ff;
    }

/* FIX: Force dropdown popup */
[data-baseweb="popover"] [role="listbox"] {
        background-color: #ffffff!important;
        color: #000!important;
    }
[data-baseweb="popover"] [role="option"] {
        background-color: #ffffff!important;
        color: #000!important;
    }
[data-baseweb="popover"] [role="option"]:hover,
[data-baseweb="popover"] [role="option"][aria-selected="true"] {
        background-color: #00a8ff!important;
        color: #ffffff!important;
    }

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
        border: 1px solid #00a8ff;
        box-shadow: 0 0 5px #00a8ff;
    }
.stButton > button {
        background-color: #00a8ff;
        color: #0a0a0a;
        border: none;
        font-weight: 600;
        border-radius: 6px;
    }
.stButton > button:hover {
        background-color: #0088cc;
        color: #ffffff;
        box-shadow: 0 0 8px #00a8ff;
    }
.stMetric {
        background-color: #1e1e1e;
        padding: 12px;
        border-radius: 8px;
        border: 1px solid #00a8ff;
    }
.stInfo {
        background-color: #1a2333;
        border-left: 4px solid #00a8ff;
    }
.stSuccess {
        background-color: #1a2e1a;
        border-left: 4px solid #00ff88;
    }
.stWarning {
        background-color: #332a1a;
        border-left: 4px solid #ffaa00;
    }
</style>
""", unsafe_allow_html=True)

# ================= SESSION STORAGE =================
if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "role" not in st.session_state:
    st.session_state.role = None

if "job_prices" not in st.session_state:
    st.session_state.job_prices = {}
if "contract_accepted" not in st.session_state:
    st.session_state.contract_accepted = {}

if "feedback_list" not in st.session_state:
    st.session_state.feedback_list = []

# NEW: Store admin notifications here
if "admin_notifications" not in st.session_state:
    st.session_state.admin_notifications = []

# ================= WEB3 =================
w3 = Web3(Web3.HTTPProvider(RPC_URL))
contract = w3.eth.contract(
    address=Web3.to_checksum_address(CONTRACT_ADDRESS),
    abi=CONTRACT_ABI
)

# ================= HEADER =================
try:
    st.image(LOGO_PATH)
except:
    st.title(APP_NAME)

st.caption(TAGLINE)
st.write(DESCRIPTION)

# ================= SIDEBAR =================
page = st.sidebar.radio("Navigation", [
    "Home", "Login", "Dashboard", "Report Issue", "Track Complaint",
    "Technician Actions", "Smart Contract", "Feedback And Reviews", "Admin Controls"
])

# ================= WALLET =================
if 'wallet' not in st.session_state:
    st.session_state.wallet = None

chain_id = streamlit_js_eval(
    js_expressions="window.ethereum? ethereum.chainId : null",
    key="chain"
)

if st.sidebar.button("Connect MetaMask"):
    connected_wallet = streamlit_js_eval(
        js_expressions="window.ethereum.request({method:'eth_requestAccounts'}).then(acc => acc[0])",
        key="connect_btn"
    )
    if connected_wallet:
        st.session_state.wallet = connected_wallet
        st.rerun()

wallet = st.session_state.wallet

if wallet and chain_id!= SEPOLIA_CHAIN_ID:
    st.sidebar.warning("Please switch MetaMask to Sepolia network")
    can_transact = False
else:
    can_transact = bool(wallet)

st.sidebar.write(f"Wallet: {wallet if wallet else 'Not connected'}")

# ================= PAGES =================
if page == "Home":
    st.header("Power Restoration Transparency Platform")
    st.markdown("""
    ### ⚡ The Problem
    South African households faces frequent power outages.

    ### 🧩 Our Solution: Block Builders
    Blockchain ensures transparency and accountability.

    ### 🚀 How It Works
    1. Log complaints
    2. Store on blockchain
    3. Assign technicians
    4. Track progress

    ### 🎯 Benefits
    - Transparency
    - Faster service
    - Trust
    """)

elif page == "Login":
    st.header("User Access")
    option = st.radio("Choose Option", ["Login", "Register"])

    if option == "Register":
        address = st.text_input("House Address")
        if st.button("Register"):
            if wallet:
                checksum_wallet = Web3.to_checksum_address(wallet)
                st.session_state.users[checksum_wallet] = address
                st.success("Registered successfully")
            else:
                st.error("Connect wallet first")

    elif option == "Login":
        if st.button("Login"):
            if not wallet:
                st.error("Connect wallet first")
                st.stop()
            try:
                checksum_wallet = Web3.to_checksum_address(wallet)
                admin_addr = contract.functions.admin().call()

                if checksum_wallet == admin_addr:
                    role = "Admin"
                elif contract.functions.isTechnician(checksum_wallet).call() or checksum_wallet == admin_addr:
                    role = "Technician"
                elif checksum_wallet in st.session_state.users:
                    role = "User"
                else:
                    st.error("Not registered")
                    role = None

                if role:
                    st.session_state.logged_in = True
                    st.session_state.role = role
                    st.success(f"Logged in as {role}")

            except Exception as e:
                st.error(f"Login error: {e}")

elif page == "Dashboard":
    st.header("System Overview")
    total = contract.functions.complaintCounter().call()
    admin = contract.functions.admin().call()
    st.metric("Total Complaints", total)
    st.info(f"Admin: {admin}")

elif page == "Report Issue":
    st.header("Report Issue")

    if st.session_state.role not in ["User", "Admin"]:
        st.warning("Users and Admins only")
    else:
        desc = st.text_input("Describe issue")

        if st.button("Submit") and can_transact:
            checksum_wallet = Web3.to_checksum_address(wallet)

            # Get ID before transaction
            next_complaint_id = contract.functions.complaintCounter().call()

            tx = contract.functions.logComplaint(desc).build_transaction({"from": checksum_wallet})

            tx_hash = streamlit_js_eval(
                js_expressions=f"ethereum.request({{method:'eth_sendTransaction',params:[{{to:'{CONTRACT_ADDRESS}',from:'{checksum_wallet}',data:'{tx['data']}'}},]}})",
                key="tx1"
            )

            if tx_hash:
                st.success(f"✅ Complaint submitted successfully!")
                st.info(f"**Your Complaint ID: {next_complaint_id}**")
                st.code(f"Save this ID: {next_complaint_id}")
                st.info(f"Transaction: https://sepolia.etherscan.io/tx/{tx_hash}")

                # NEW: Save notification for admin to see in Admin Controls
                notification = {
                    "id": next_complaint_id,
                    "description": desc,
                    "submitter": checksum_wallet,
                    "tx_hash": tx_hash
                }
                st.session_state.admin_notifications.append(notification)
                st.info("Admin has been notified under Admin Controls tab")

elif page == "Track Complaint":
    st.header("Track Complaint")
    cid = st.number_input("Complaint ID", min_value=0)

    if st.button("Check"):
        data = contract.functions.complaints(cid).call()
        st.info(f"Issue: {data[0]}")
        st.info(f"Client: {data[1]}")
        st.info(f"Technician: {data[2]}")
        st.success(f"Status: {STATUS_LABELS[data[3]]}")

elif page == "Technician Actions":
    st.header("Technician Panel")

    admin_addr = contract.functions.admin().call()
    is_tech = False
    if wallet:
        checksum_wallet = Web3.to_checksum_address(wallet)
        is_tech = contract.functions.isTechnician(checksum_wallet).call() or checksum_wallet == admin_addr

    if not is_tech:
        st.warning("Technicians and Admins only")
    else:
        st.subheader("Update Complaint")
        cid = st.number_input("Complaint ID", min_value=0, key="tech_cid")
        tech_addr = st.text_input("Technician Address", placeholder="0x...")
        status = st.selectbox("Status", list(STATUS_LABELS.keys()), format_func=lambda x: STATUS_LABELS[x])

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Assign Technician") and can_transact:
                if not tech_addr:
                    st.error("Enter technician address first")
                else:
                    try:
                        checksum_wallet = Web3.to_checksum_address(wallet)
                        checksum_tech = Web3.to_checksum_address(tech_addr)
                        tx = contract.functions.assignTechnician(cid, checksum_tech).build_transaction({"from": checksum_wallet})

                        tx_hash = streamlit_js_eval(
                            js_expressions=f"ethereum.request({{method:'eth_sendTransaction',params:[{{to:'{CONTRACT_ADDRESS}',from:'{checksum_wallet}',data:'{tx['data']}'}},]}})",
                            key="tx_assign"
                        )
                        if tx_hash:
                            st.success(f"Technician assigned! Tx: https://sepolia.etherscan.io/tx/{tx_hash}")
                    except Exception as e:
                        st.error(f"Error: {e}")

        with col2:
            if st.button("Update Status") and can_transact:
                try:
                    checksum_wallet = Web3.to_checksum_address(wallet)
                    tx = contract.functions.updateComplaintStatus(cid, status).build_transaction({"from": checksum_wallet})

                    tx_hash = streamlit_js_eval(
                        js_expressions=f"ethereum.request({{method:'eth_sendTransaction',params:[{{to:'{CONTRACT_ADDRESS}',from:'{checksum_wallet}',data:'{tx['data']}'}},]}})",
                        key="tx_status"
                    )
                    if tx_hash:
                        st.success(f"Status updated! Tx: https://sepolia.etherscan.io/tx/{tx_hash}")
                except Exception as e:
                    st.error(f"Error: {e}")

elif page == "Smart Contract":
    st.header("Smart Contract Management")
    if not st.session_state.logged_in:
        st.warning("Please login first")
        st.stop()

    cid = st.number_input("Complaint ID", min_value=0, key="sc_cid")
    current_price = st.session_state.job_prices.get(cid, 0)
    is_accepted = st.session_state.contract_accepted.get(cid, False)

    st.info(f"Current Price: {current_price} ETH")
    st.info(f"Contract Status: {'Accepted' if is_accepted else 'Pending'}")

    admin_addr = contract.functions.admin().call()
    is_tech = False
    if wallet:
        checksum_wallet = Web3.to_checksum_address(wallet)
        is_tech = contract.functions.isTechnician(checksum_wallet).call() or checksum_wallet == admin_addr

    if is_tech:
        st.subheader("Technician: Set Job Price")
        new_price = st.number_input("New Price (ETH)", min_value=0.0, step=0.01, key="price_input")
        if st.button("Update Price") and can_transact:
            st.session_state.job_prices[cid] = new_price
            st.success(f"Price updated to {new_price} ETH")
            st.rerun()

    if st.session_state.role in ["User", "Admin"]:
        st.subheader("User: Accept Contract")
        if current_price == 0:
            st.warning("Technician hasn't set a price yet")
        elif is_accepted:
            st.success("Contract already accepted")
        else:
            if st.button("Accept Contract") and can_transact:
                st.session_state.contract_accepted[cid] = True
                st.success(f"Contract for Complaint #{cid} accepted!")
                st.rerun()

    if st.session_state.role == "Admin":
        st.subheader("Admin: Edit Contract")
        admin_price = st.number_input("Force Set Price (ETH)", min_value=0.0, step=0.01, key="admin_price")
        admin_accept = st.checkbox("Force Accept Contract", value=is_accepted, key="admin_accept")
        if st.button("Save Admin Changes") and can_transact:
            st.session_state.job_prices[cid] = admin_price
            st.session_state.contract_accepted[cid] = admin_accept
            st.success("Admin changes saved")
            st.rerun()

elif page == "Feedback And Reviews":
    st.header("Feedback")
    feedback = st.text_area("Your feedback")

    if st.button("Submit Feedback"):
        if feedback.strip():
            feedback_entry = {
                "wallet": wallet if wallet else "Anonymous",
                "feedback": feedback,
                "timestamp": "Now"
            }
            st.session_state.feedback_list.append(feedback_entry)
            st.success("Thank you for your feedback!")
        else:
            st.error("Please enter feedback before submitting")

    st.subheader("All Feedback")
    if st.session_state.feedback_list:
        for i, fb in enumerate(reversed(st.session_state.feedback_list)):
            st.markdown(f"**Feedback #{len(st.session_state.feedback_list) - i}**")
            st.info(f"**From:** {fb['wallet'][:10]}... \n**Message:** {fb['feedback']}")
    else:
        st.write("No feedback submitted yet.")

elif page == "Admin Controls":
    st.header("Admin Panel")
    if st.session_state.role!= "Admin":
        st.warning("Admin only")
        st.stop()

    # NEW: Show admin notifications
    st.subheader("🚨 New Complaint Notifications")
    if st.session_state.admin_notifications:
        for i, notif in enumerate(reversed(st.session_state.admin_notifications)):
            with st.expander(f"Complaint #{notif['id']} - {notif['submitter'][:10]}..."):
                st.write(f"**ID:** {notif['id']}")
                st.write(f"**Description:** {notif['description']}")
                st.write(f"**Submitted by:** {notif['submitter']}")
                st.write(f"**TX:** https://sepolia.etherscan.io/tx/{notif['tx_hash']}")
                if st.button(f"Mark as Read #{notif['id']}", key=f"read_{i}"):
                    st.session_state.admin_notifications.pop(len(st.session_state.admin_notifications) - 1 - i)
                    st.rerun()
    else:
        st.info("No new complaints")

    st.divider()

    st.subheader("Add Technician")
    addr = st.text_input("Technician Address", placeholder="0x...")
    name = st.text_input("Name")

    if st.button("Add Tech") and can_transact:
        if not addr.strip():
            st.error("Please enter a technician address")
        else:
            try:
                addr = addr.strip().lower()
                if not addr.startswith("0x"):
                    addr = "0x" + addr

                if len(addr)!= 42:
                    st.error(f"Invalid address length. You entered {len(addr)} characters.")
                    st.stop()

                if not all(c in '0123456789abcdef' for c in addr[2:]):
                    st.error("Address contains invalid characters.")
                    st.stop()

                checksum_addr = Web3.to_checksum_address(addr)
                checksum_admin = Web3.to_checksum_address(wallet)

                tx = contract.functions.addTechnician(checksum_addr, name).build_transaction({"from": checksum_admin})

                tx_hash = streamlit_js_eval(
                    js_expressions=f"ethereum.request({{method:'eth_sendTransaction',params:[{{to:'{CONTRACT_ADDRESS}',from:'{checksum_admin}',data:'{tx['data']}'}},]}})",
                    key="tx3"
                )

                if tx_hash:
                    st.success(f"Technician {name} added! Tx: https://sepolia.etherscan.io/tx/{tx_hash}")
            except Exception as e:
                st.error(f"Error: {e}")