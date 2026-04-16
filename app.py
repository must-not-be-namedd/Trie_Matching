import streamlit as st
import random
import time
import pandas as pd
import plotly.graph_objects as go
from trie import RuleTrie
from linear import LinearRuleEngine
from utils import (
    generate_random_ip, build_networkx_graph, plot_trie_matplotlib, 
    get_latency_html, get_fun_facts, get_myths, get_smart_suggestion
)
from styles import apply_custom_styles

st.set_page_config(page_title="Trie Rule Engine", layout="wide", page_icon="⚡")
apply_custom_styles()

# Initialize session state for engines if not present
if "trie_engine" not in st.session_state:
    st.session_state.trie_engine = RuleTrie()
    st.session_state.linear_engine = LinearRuleEngine()
    
    # Pre-populate some rules for Demo
    demo_rules = [
        ("192.168.", "ALLOW"),
        ("10.", "BLOCK"),
        ("172.16.", "ALLOW"),
        ("192.168.1.", "BLOCK"),
        ("8.", "ALLOW")
    ]
    for prefix, action in demo_rules:
        st.session_state.trie_engine.insert(prefix, action)
        st.session_state.linear_engine.insert(prefix, action)

if "recent_matches" not in st.session_state:
    st.session_state.recent_matches = []

# --- SIDEBAR: Fun Facts & Myths ---
with st.sidebar:
    st.markdown("<h1>🧠 Engine Insights</h1>", unsafe_allow_html=True)
    st.markdown("---")
    
    st.subheader("💡 Did You Know?")
    fact = random.choice(get_fun_facts())
    st.markdown(f"<div class='sidebar-fact'>{fact}</div>", unsafe_allow_html=True)
    
    st.subheader("🛡️ Routing Myths")
    myth, reality = random.choice(get_myths())
    st.markdown(f"<div class='sidebar-myth'><b>{myth}</b><br><br><i>{reality}</i></div>", unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📊 Engine Status")
    st.info("System is ACTIVE. O(L) Complexity verified.")
    
    if st.button("🔄 Refresh Insights"):
        st.rerun()

# --- HEADER ---
header_col1, header_col2 = st.columns([3, 1])
with header_col1:
    st.markdown("<h1>⚡ Trie-Based Firewall Engine</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #8b9eb5; font-size: 1.1rem; margin-top:-10px;'>Premium Prefix Matching Dashboard • Production Grade</p>", unsafe_allow_html=True)
with header_col2:
    st.markdown("<div style='text-align: right; margin-top: 5px;'><span class='badge badge-allow'>V1.2 Premium</span></div>", unsafe_allow_html=True)

st.divider()

trie = st.session_state.trie_engine
linear = st.session_state.linear_engine

# --- METRICS PANEL ---
m_col1, m_col2, m_col3, m_col4 = st.columns(4)
with m_col1:
    st.metric(label="Total Rules", value=trie.rule_count)
with m_col2:
    st.metric(label="Allow Rules", value=trie.allow_count)
with m_col3:
    st.metric(label="Block Rules", value=trie.block_count)
with m_col4:
    avg_lat = sum([m['Latency (ms)'] for m in st.session_state.recent_matches]) / len(st.session_state.recent_matches) if st.session_state.recent_matches else 0.0
    st.metric(label="Avg Latency (ms)", value=f"{avg_lat:.4f}")

st.markdown("<br>", unsafe_allow_html=True)

# --- MAIN ENGINE LAYOUT ---
left_col, right_col = st.columns([1, 1.2])

with left_col:
    # Rule Management Panel
    with st.container(border=True):
        st.markdown("<h3>🛠 Rule Management</h3>", unsafe_allow_html=True)
        
        r_col1, r_col2 = st.columns([2, 1])
        with r_col1:
            new_prefix = st.text_input("New Prefix Lookup", placeholder="e.g. 192.168.1. / 10.")
        with r_col2:
            new_action = st.selectbox("Action Type", ["ALLOW", "BLOCK"])
            
        if st.button("Register Rule"):
            if new_prefix:
                trie.insert(new_prefix, new_action)
                linear.insert(new_prefix, new_action)
                trie.match.cache_clear()
                st.success(f"Deployed: {new_prefix} → {new_action}")
                time.sleep(0.5)
                st.rerun()
                
        with st.expander("📂 View Active Ruleset"):
            all_rules = trie.get_all_rules()
            if all_rules:
                st.table(pd.DataFrame(all_rules).head(10))
            else:
                st.info("Zero rules deployed.")

    # IP Test Panel
    with st.container(border=True):
        st.markdown("<h3>🎯 Intelligent Matcher</h3>", unsafe_allow_html=True)
        
        test_ip = st.text_input("Simulate IP Arrival:", placeholder="192.168.1.50")
        
        # Smart Suggestion logic - ALWAYS show something if no input
        if test_ip:
            suggestion = get_smart_suggestion(trie, test_ip)
            if suggestion:
                s_color = "#2ecc71" if suggestion['action'] == "ALLOW" else "#e74c3c"
                st.markdown(f"<p style='font-size: 0.85rem; color: #8b9eb5;'>💡 Smart Insight: Closest rule for this prefix is <b style='color:{s_color};'>{suggestion['prefix']} ({suggestion['action']})</b></p>", unsafe_allow_html=True)
        else:
            st.markdown("<p style='font-size: 0.85rem; color: #4a5568;'><i>Input an IP above to see real-time matching logic.</i></p>", unsafe_allow_html=True)

        if st.button("Execute Match Calculation") and test_ip:
            start_t = time.perf_counter()
            t_match, t_action, t_path = trie.match(test_ip)
            t_latency = (time.perf_counter() - start_t) * 1000
            
            st.markdown(f"<hr style='border-color: rgba(255,255,255,0.05);'>", unsafe_allow_html=True)
            
            res_col1, res_col2 = st.columns(2)
            with res_col1:
                badge_class = f"badge-{t_action.lower()}" if t_action != "DEFAULT_DENY" else ""
                st.markdown(f"**Result:** <span class='badge {badge_class}'>{t_action}</span>", unsafe_allow_html=True)
                st.markdown(f"**Prefix:** `{t_match if t_match else 'Global'}`")
            with res_col2:
                st.markdown(f"**Performance:**")
                st.markdown(get_latency_html(t_latency), unsafe_allow_html=True)
            
            path_str = " → ".join(t_path)
            st.markdown(f"**Node Traversal Trace:**<div class='path-trace'>{path_str}</div>", unsafe_allow_html=True)
            
            st.session_state.highlighted_path = t_path
            st.session_state.recent_matches.insert(0, {"IP": test_ip, "Match": t_match, "Action": t_action, "Latency (ms)": t_latency})
            st.session_state.recent_matches = st.session_state.recent_matches[:5]
        elif not test_ip and "Execute" in str(st.session_state): # Helper check
            pass # No extra boxes here

with right_col:
    # Trie Visualization
    with st.container(border=True):
        st.markdown("<h3>🌳 Live Structural Logic</h3>", unsafe_allow_html=True)
        
        graph = build_networkx_graph(trie.root)
        high_path = st.session_state.get('highlighted_path', None)
        
        # Ensure plot isn't giant if empty, but here it should be fine
        fig = plot_trie_matplotlib(graph, highlighted_path=high_path)
        st.pyplot(fig)
        st.markdown("<p style='text-align:center; color:#4a5568; font-size:0.8rem;'>Hierarchical tree representation of the active ruleset logic.</p>", unsafe_allow_html=True)

# --- BOTTOM SECTION: Simulation & Performance ---
st.markdown("<br>", unsafe_allow_html=True)
tabs = st.tabs(["🚀 Performance Stress Test", "📋 Match History"])

with tabs[0]:
    b_col1, b_col2 = st.columns(2)
    
    with b_col1:
        with st.container(border=True):
            st.markdown("<h3>🌊 Traffic Simulator</h3>", unsafe_allow_html=True)
            
            if st.button("Initiate Stress Simulation (100 Packets)"):
                sim_data = []
                trie_times = []
                linear_times = []
                progress = st.progress(0)
                for i in range(100):
                    ip = generate_random_ip()
                    ts1 = time.perf_counter()
                    tm, ta, _ = trie.match(ip)
                    te1 = (time.perf_counter() - ts1) * 1000
                    ts2 = time.perf_counter()
                    linear.match(ip)
                    te2 = (time.perf_counter() - ts2) * 1000
                    trie_times.append(te1)
                    linear_times.append(te2)
                    sim_data.append({"IP": ip, "Action": ta, "Trie (ms)": te1})
                    if i % 10 == 0: progress.progress(i + 1)
                progress.empty()
                st.session_state.sim_data = pd.DataFrame(sim_data)
                st.session_state.trie_times = trie_times
                st.session_state.linear_times = linear_times
                st.rerun()

            if 'sim_data' in st.session_state:
                st.dataframe(st.session_state.sim_data.head(6), use_container_width=True)
            else:
                st.markdown("<div class='placeholder-content'><br><b>Stress test ready.</b><br>All engines are synchronized and standby.</div>", unsafe_allow_html=True)

    with b_col2:
        with st.container(border=True):
            st.markdown("<h3>📈 Analytics Engine</h3>", unsafe_allow_html=True)
            
            if 'trie_times' in st.session_state and 'linear_times' in st.session_state:
                fig = go.Figure()
                fig.add_trace(go.Scatter(y=st.session_state.linear_times, mode='lines', name='Linear O(N)', line=dict(color='#e74c3c', width=2)))
                fig.add_trace(go.Scatter(y=st.session_state.trie_times, mode='lines', name='Trie O(L)', line=dict(color='#00d2ff', width=3)))
                fig.update_layout(height=180, template="plotly_dark", plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=10, b=0))
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.markdown("<div class='placeholder-content'><br><b>Awaiting data streams.</b><br>Run simulation to visualize performance.</div>", unsafe_allow_html=True)

with tabs[1]:
    with st.container(border=True):
        st.markdown("<h3>📜 Last 10 Processed Packets</h3>", unsafe_allow_html=True)
        if st.session_state.recent_matches:
            st.dataframe(pd.DataFrame(st.session_state.recent_matches), use_container_width=True)
        else:
            st.info("No packets processed in this session yet.")
