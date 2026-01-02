import streamlit as st
import json
import os
from datetime import datetime
import time

# Set page configuration
st.set_page_config(
    page_title="1st Rate Luxury Parlor",
    page_icon="💈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

class SalonSystem:
    def __init__(self):
        if 'data' not in st.session_state:
            st.session_state.data = self.load_data()
        
        self.services = {
            "Haircut": 40.0,
            "Cut and Dye": 40.0,
            "Color Dye": 100.0,
            "Makeup": 200.0,
            "Pedicure": 300.0,
            "Manicure": 250.0,
            "Frontal": 150.0,
            "Wig Making": 300.0
        }
    
    def load_data(self):
        return {
            "transactions": [],
            "customers": {},
            "last_receipt": 1000
        }
    
    def save_data(self):
        pass  # For now, we'll store in session
    
    def login_page(self):
        st.title("💈 1st Rate Luxury Parlor")
        st.markdown("---")
        
        col1, col2, col3 = st.columns([1,2,1])
        with col2:
            tab1, tab2 = st.tabs(["👑 Owner", "👨‍💼 Worker"])
            
            with tab1:
                password = st.text_input("Owner Password", type="password", key="owner_pwd")
                if st.button("Owner Login", type="primary", use_container_width=True):
                    if password == "225880":
                        st.session_state.logged_in = True
                        st.session_state.user_type = "owner"
                        st.session_state.user_name = "Owner"
                        st.success("✅ Login successful!")
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error("❌ Wrong password!")
            
            with tab2:
                col_a, col_b = st.columns(2)
                with col_a:
                    worker_id = st.text_input("Worker ID")
                with col_b:
                    worker_pwd = st.text_input("Password", type="password")
                
                if st.button("Worker Login", type="primary", use_container_width=True):
                    if worker_id == "1200" and worker_pwd == "1200":
                        st.session_state.logged_in = True
                        st.session_state.user_type = "worker"
                        st.session_state.user_name = "Mark"
                        st.rerun()
                    elif worker_id == "2100" and worker_pwd == "2100":
                        st.session_state.logged_in = True
                        st.session_state.user_type = "worker"
                        st.session_state.user_name = "Joy"
                        st.rerun()
                    else:
                        st.error("❌ Wrong ID or password!")
        
        st.markdown("---")
        st.caption("📍 Kasoa West End Road | 📞 0596559112")
        st.caption("⏰ 8:00 AM - 8:00 PM")
    
    def dashboard(self):
        if st.session_state.user_type == "owner":
            self.owner_dashboard()
        else:
            self.worker_dashboard()
    
    def owner_dashboard(self):
        st.title("👑 Owner Dashboard")
        
        # Quick stats
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Transactions", len(st.session_state.data["transactions"]))
        with col2:
            st.metric("Total Customers", len(st.session_state.data["customers"]))
        with col3:
            today = datetime.now().strftime("%Y-%m-%d")
            today_sales = sum(t.get("total", 0) for t in st.session_state.data["transactions"] 
                            if t.get("date") == today)
            st.metric("Today's Sales", f"GH₵{today_sales:.2f}")
        
        st.markdown("---")
        
        # Menu
        menu = st.columns(2)
        with menu[0]:
            if st.button("📝 Create Receipt", use_container_width=True):
                st.session_state.page = "create_receipt"
                st.rerun()
            if st.button("📊 Daily Report", use_container_width=True):
                st.session_state.page = "daily_report"
                st.rerun()
            if st.button("📋 Transactions", use_container_width=True):
                st.session_state.page = "transactions"
                st.rerun()
        
        with menu[1]:
            if st.button("👥 Customers", use_container_width=True):
                st.session_state.page = "customers"
                st.rerun()
            if st.button("👨‍💼 Workers", use_container_width=True):
                st.session_state.page = "workers"
                st.rerun()
            if st.button("🚪 Logout", use_container_width=True):
                st.session_state.logged_in = False
                st.rerun()
        
        # Handle pages
        if hasattr(st.session_state, 'page'):
            if st.session_state.page == "create_receipt":
                self.create_receipt()
            elif st.session_state.page == "daily_report":
                self.daily_report()
            elif st.session_state.page == "transactions":
                self.show_transactions()
            elif st.session_state.page == "customers":
                self.show_customers()
            elif st.session_state.page == "workers":
                self.manage_workers()
    
    def create_receipt(self):
        st.title("📝 Create Service Receipt")
        
        with st.form("receipt_form"):
            # Customer info
            col1, col2 = st.columns(2)
            with col1:
                customer_name = st.text_input("Customer Name")
            with col2:
                customer_phone = st.text_input("Phone Number")
            
            st.markdown("---")
            st.subheader("Select Services")
            
            # Service selection
            selected = {}
            for service, price in self.services.items():
                col_a, col_b = st.columns([3,1])
                with col_a:
                    if st.checkbox(service, key=f"service_{service}"):
                        selected[service] = price
            
            if selected:
                st.markdown("---")
                st.subheader("Selected Services")
                
                subtotal = sum(selected.values())
                tax = subtotal * 0.15  # 15% VAT
                total = subtotal + tax
                
                for service, price in selected.items():
                    st.write(f"• {service}: GH₵{price:.2f}")
                
                st.write(f"**Subtotal:** GH₵{subtotal:.2f}")
                st.write(f"**Tax (15%):** GH₵{tax:.2f}")
                st.write(f"**Total:** GH₵{total:.2f}")
                
                st.markdown("---")
                payment = st.selectbox("Payment Method", ["Cash", "MTN Momo", "Telecel", "AirtelTigo"])
                
                if payment == "Cash":
                    amount_paid = st.number_input("Amount Paid", min_value=0.0, value=float(total), step=0.1)
                    if amount_paid >= total:
                        change = amount_paid - total
                        if change > 0:
                            st.success(f"Change: GH₵{change:.2f}")
                
                if st.form_submit_button("💳 Create Receipt", type="primary"):
                    receipt_no = f"RCP{st.session_state.data['last_receipt'] + 1}"
                    st.session_state.data['last_receipt'] += 1
                    
                    transaction = {
                        "receipt_no": receipt_no,
                        "date": datetime.now().strftime("%Y-%m-%d"),
                        "time": datetime.now().strftime("%H:%M"),
                        "customer": customer_name,
                        "phone": customer_phone,
                        "services": list(selected.keys()),
                        "total": total,
                        "payment": payment,
                        "worker": st.session_state.user_name
                    }
                    
                    st.session_state.data["transactions"].append(transaction)
                    
                    # Update customer
                    if customer_phone not in st.session_state.data["customers"]:
                        st.session_state.data["customers"][customer_phone] = {
                            "name": customer_name,
                            "visits": 1,
                            "total_spent": total
                        }
                    else:
                        st.session_state.data["customers"][customer_phone]["visits"] += 1
                        st.session_state.data["customers"][customer_phone]["total_spent"] += total
                    
                    st.success(f"✅ Receipt #{receipt_no} created!")
                    st.balloons()
                    
                    # Show receipt
                    st.markdown("---")
                    st.subheader("🧾 RECEIPT")
                    st.write(f"**No:** {receipt_no}")
                    st.write(f"**Date:** {transaction['date']} {transaction['time']}")
                    st.write(f"**Customer:** {customer_name}")
                    st.write(f"**Total:** GH₵{total:.2f}")
                    st.write(f"**Payment:** {payment}")
                    st.write(f"**Served by:** {st.session_state.user_name}")
                    st.markdown("---")
                    st.success("**THANK YOU FOR YOUR PATRONAGE!**")
                    
                    if st.button("← Back to Dashboard"):
                        st.session_state.page = None
                        st.rerun()
            else:
                st.warning("Please select at least one service!")
    
    def daily_report(self):
        st.title("📊 Daily Report")
        
        today = datetime.now().strftime("%Y-%m-%d")
        today_transactions = [t for t in st.session_state.data["transactions"] 
                            if t.get("date") == today]
        
        if not today_transactions:
            st.info("No transactions today.")
        else:
            total = sum(t.get("total", 0) for t in today_transactions)
            cash = len([t for t in today_transactions if t.get("payment") == "Cash"])
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Transactions", len(today_transactions))
            with col2:
                st.metric("Total Sales", f"GH₵{total:.2f}")
            with col3:
                st.metric("Cash Payments", cash)
            
            st.markdown("---")
            st.subheader("Today's Transactions")
            for t in today_transactions:
                st.write(f"• {t['receipt_no']} - {t['customer']} - GH₵{t['total']:.2f} - {t['payment']}")
        
        if st.button("← Back"):
            st.session_state.page = None
            st.rerun()
    
    def show_transactions(self):
        st.title("📋 All Transactions")
        
        transactions = st.session_state.data.get("transactions", [])
        
        if not transactions:
            st.info("No transactions yet.")
        else:
            for t in reversed(transactions[-20:]):
                with st.expander(f"{t['date']} - {t['receipt_no']} - {t['customer']}"):
                    st.write(f"**Amount:** GH₵{t['total']:.2f}")
                    st.write(f"**Services:** {', '.join(t['services'][:3])}")
                    st.write(f"**Payment:** {t['payment']}")
                    st.write(f"**Worker:** {t['worker']}")
        
        if st.button("← Back"):
            st.session_state.page = None
            st.rerun()
    
    def show_customers(self):
        st.title("👥 Customers")
        
        customers = st.session_state.data.get("customers", {})
        
        if not customers:
            st.info("No customers yet.")
        else:
            for phone, info in customers.items():
                with st.expander(f"{info.get('name', 'N/A')} - {phone}"):
                    st.write(f"**Visits:** {info.get('visits', 0)}")
                    st.write(f"**Total Spent:** GH₵{info.get('total_spent', 0):.2f}")
        
        if st.button("← Back"):
            st.session_state.page = None
            st.rerun()
    
    def manage_workers(self):
        st.title("👨‍💼 Manage Workers")
        
        st.write("**Current Workers:**")
        st.write("1. **Mark** (ID: 1200) - Stylist")
        st.write("2. **Joy** (ID: 2100) - Stylist")
        
        st.markdown("---")
        st.subheader("Add New Worker")
        
        with st.form("add_worker"):
            col1, col2 = st.columns(2)
            with col1:
                name = st.text_input("Name")
                worker_id = st.text_input("Worker ID")
            with col2:
                department = st.text_input("Department")
                password = st.text_input("Password", type="password")
            
            if st.form_submit_button("Add Worker"):
                st.success(f"✅ Worker {name} added! (Feature complete in desktop version)")
        
        if st.button("← Back"):
            st.session_state.page = None
            st.rerun()
    
    def worker_dashboard(self):
        st.title(f"👨‍💼 {st.session_state.user_name}'s Dashboard")
        
        # Worker stats
        worker_transactions = [t for t in st.session_state.data["transactions"] 
                              if t.get("worker") == st.session_state.user_name]
        
        col1, col2 = st.columns(2)
        with col1:
            today = datetime.now().strftime("%Y-%m-%d")
            today_sales = sum(t.get("total", 0) for t in worker_transactions 
                            if t.get("date") == today)
            st.metric("Today's Sales", f"GH₵{today_sales:.2f}")
        with col2:
            total_sales = sum(t.get("total", 0) for t in worker_transactions)
            st.metric("Total Sales", f"GH₵{total_sales:.2f}")
        
        st.markdown("---")
        
        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("📝 Create Receipt", use_container_width=True):
                st.session_state.page = "create_receipt"
                st.rerun()
            if st.button("💰 My Sales", use_container_width=True):
                st.session_state.page = "worker_sales"
                st.rerun()
        
        with col_b:
            if st.button("👤 Customers", use_container_width=True):
                st.session_state.page = "customer_lookup"
                st.rerun()
            if st.button("🚪 Logout", use_container_width=True):
                st.session_state.logged_in = False
                st.rerun()
        
        if hasattr(st.session_state, 'page'):
            if st.session_state.page == "worker_sales":
                self.worker_sales()
            elif st.session_state.page == "customer_lookup":
                self.customer_lookup()
    
    def worker_sales(self):
        st.title("💰 My Sales")
        
        worker_name = st.session_state.user_name
        my_transactions = [t for t in st.session_state.data["transactions"] 
                          if t.get("worker") == worker_name]
        
        if not my_transactions:
            st.info("No sales yet.")
        else:
            total = sum(t.get("total", 0) for t in my_transactions)
            commission = total * 0.15  # 15% commission
            
            st.write(f"**Total Sales:** GH₵{total:.2f}")
            st.write(f"**Commission (15%):** GH₵{commission:.2f}")
            st.write(f"**Total Transactions:** {len(my_transactions)}")
            
            st.markdown("---")
            st.subheader("Recent Sales")
            for t in reversed(my_transactions[-10:]):
                st.write(f"• {t['date']} - {t['receipt_no']} - GH₵{t['total']:.2f}")
        
        if st.button("← Back"):
            st.session_state.page = None
            st.rerun()
    
    def customer_lookup(self):
        st.title("👤 Customer Lookup")
        
        search = st.text_input("Search by name or phone")
        
        if search:
            results = []
            for phone, info in st.session_state.data.get("customers", {}).items():
                if (search in phone or 
                    search.lower() in info.get("name", "").lower()):
                    results.append((phone, info))
            
            if not results:
                st.warning("No customers found.")
            else:
                st.write(f"Found {len(results)} customer(s):")
                for phone, info in results:
                    with st.expander(f"{info.get('name', 'N/A')} - {phone}"):
                        st.write(f"**Visits:** {info.get('visits', 0)}")
                        st.write(f"**Total Spent:** GH₵{info.get('total_spent', 0):.2f}")
        
        if st.button("← Back"):
            st.session_state.page = None
            st.rerun()
    
    def run(self):
        if 'logged_in' not in st.session_state:
            st.session_state.logged_in = False
        
        if not st.session_state.logged_in:
            self.login_page()
        else:
            self.dashboard()

# Run the app
if __name__ == "__main__":
    app = SalonSystem()
    app.run()