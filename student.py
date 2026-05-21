import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pypdf import PdfReader
from data_source import STREAMS, YEARS

st.set_page_config(page_title="Career Navigator Platform", page_icon="🎓", layout="wide")

st.title("🎓 Multi-Skill Career Navigator & Target Matcher")
st.write("Analyze core domain competencies, visualize timelines, and verify resume target alignments.")
st.markdown("---")

# --- SIDEBAR DROPDOWN CONTROLS ---
st.sidebar.header("👤 Candidate Dossier")
user_name = st.sidebar.text_input("Candidate Name:", "Engineering Student")

selected_stream = st.sidebar.selectbox("Academic Faculty / Stream:", list(STREAMS.keys()))
available_domains = STREAMS[selected_stream]
selected_domain = st.sidebar.selectbox("Specialized Career Domain:", list(available_domains.keys()))

# Safely extract core data structures using standard keys
domain_data = available_domains[selected_domain]
skills_list = domain_data["Skills"]
resources_dict = domain_data["Resources"]
historical_data = domain_data["Historical_Demand"]
salary_data = domain_data["Salary_Trend"]

tab1, tab2, tab3, tab4 = st.tabs([
    "📈 10-Year Market Metrics", 
    "🗺️ Complete Dynamic Roadmap Flow", 
    "📄 Automated Resume Check",
    "📊 Progress Profile Metrics"
])

# --- TAB 1: 10-YEAR HISTORICAL DEMAND & SALARY TRAJECTORY ---
with tab1:
    st.header(f"📊 Market Demand & Compensation Overview: {selected_domain}")
    
    # Grid Layout for Top Metric Callouts
    m1, m2 = st.columns(2)
    
    with m1:
        val_2017 = historical_data[0]
        val_2026 = historical_data[-1]
        total_growth = ((val_2026 - val_2017) / val_2017) * 100
        st.metric("10-Year Market Demand Growth", f"+{total_growth:.1f}%")
        
    with m2:
        start_salary = salary_data[0]
        end_salary = salary_data[-1]
        salary_growth = ((end_salary - start_salary) / start_salary) * 100
        st.metric(label="Current Average Compensation", value=f"₹{end_salary:.1f} LPA", delta=f"+{salary_growth:.1f}% Growth")

    st.markdown("---")
    
    # Chart 1: Market Demand (UPDATED TO BAR CHART)
    st.subheader("📊 10-Year Market Demand Trend Index")
    fig1, ax1 = plt.subplots(figsize=(10, 3.2))
    ax1.bar(YEARS, historical_data, color='#34495e', alpha=0.85, width=0.5)
    ax1.set_ylabel("Market Demand Index", fontsize=9, fontweight='bold')
    ax1.grid(True, linestyle='--', alpha=0.5)
    ax1.set_xticks(YEARS)
    plt.tight_layout()
    st.pyplot(fig1)

    st.markdown("---")

    # Chart 2: Domain Average Salary Trend (UPDATED TO LINE CHART & INR)
    st.subheader("📈 10-Year Average Salary Trend Evolution (INR)")
    fig2, ax2 = plt.subplots(figsize=(10, 3.2))
    ax2.plot(YEARS, salary_data, color='#27ae60', linestyle='-', linewidth=2.5, marker='o', label="Average Base Salary")
    ax2.set_ylabel("Average Salary (LPA in INR)", fontsize=9, fontweight='bold')
    ax2.set_xlabel("Fiscal Operational Year", fontsize=9, fontweight='bold')
    ax2.grid(True, linestyle='--', alpha=0.5)
    ax2.set_xticks(YEARS)
    ax2.legend(loc="upper left")
    plt.tight_layout()
    st.pyplot(fig2)

# --- TAB 2: VERTICAL ROADMAP FLOWCHART (CHECKS ALL LIBRARIES & SKILLS) ---
with tab2:
    st.header("🗺️ Sequential Learning Timeline")
    
    all_resume_matches = st.session_state.get('all_resume_matches', [])
    num_skills = len(skills_list)
    
    fig3, ax3 = plt.subplots(figsize=(10, num_skills * 0.9))
    ax3.axvline(x=0, color='#bdc3c7', linestyle='-', linewidth=3, zorder=1)
    
    for index, skill in enumerate(skills_list):
        y_pos = num_skills - index
        
        is_verified = skill in all_resume_matches
        node_color = '#2ecc71' if is_verified else '#3498db'
        status_label = f"✓ {skill}" if is_verified else f"{index+1}. {skill}"
        
        ax3.scatter(0, y_pos, color=node_color, s=350, edgecolor='white', linewidth=2, zorder=2)
        x_text_offset = 0.4 if index % 2 == 0 else -4.2
        
        ax3.text(
            x_text_offset, y_pos, status_label,
            ha='left', va='center', fontsize=10, fontweight='bold',
            bbox=dict(boxstyle="round,pad=0.4", facecolor='#f8f9fa', edgecolor=node_color, linewidth=1.5, alpha=0.95)
        )
        
    ax3.set_xlim(-4.5, 4.5)
    ax3.set_ylim(0.5, num_skills + 0.8)
    ax3.axis('off')
    plt.tight_layout()
    st.pyplot(fig3)
    
    st.markdown("---")
    st.markdown("### 📋 Quick Reference Resource Reference Guide")
    
    search_query = st.text_input("🔍 Search Curriculum Documentation Node:", "").lower()
    
    manual_skills = []
    cols = st.columns(2)
    filtered_skills = [s for s in skills_list if search_query in s.lower()] if search_query else skills_list
    
    if filtered_skills:
        for idx, skill in enumerate(filtered_skills):
            target_col = cols[idx % 2]
            with target_col:
                is_pre_checked = skill in all_resume_matches
                if st.checkbox(f"Mastered: {skill}", key=f"road_{skill}", value=is_pre_checked):
                    manual_skills.append(skill)
                st.caption(f"↳ [Study Guide Documentation]({resources_dict.get(skill, 'https://google.com')})")
    else:
        st.caption("*No matches found in standard blueprint registry.*")

# --- TAB 3: RESUME PDF PARSER AND RE-MATCH ENGINE (MATCHES ALL TAB 2 SKILLS) ---
with tab3:
    st.header("📄 Unstructured Document Parser")
    st.write("Scans documents for all skills and libraries displayed on your timeline roadmap.")
    
    uploaded_file = st.file_uploader("Upload Document (PDF Only)", type=["pdf"], key="synchronized_all_skills_uploader")
    
    parsed_core_skills = []
    missing_core_skills = []
    
    if uploaded_file is not None:
        if st.session_state.get('last_processed_file') != uploaded_file.name:
            try:
                with st.spinner("Analyzing profile documentation structures..."):
                    pdf_reader = PdfReader(uploaded_file)
                    extracted_text = ""
                    for page in pdf_reader.pages:
                        text_chunk = page.extract_text()
                        if text_chunk:
                            extracted_text += text_chunk + " "
                    
                    clean_text = extracted_text.lower()
                    
                    comprehensive_matches = []
                    for skill in skills_list:
                        if skill.lower() in clean_text:
                            comprehensive_matches.append(skill)
                    
                    st.session_state['all_resume_matches'] = comprehensive_matches
                    st.session_state['tracked_resume_skills'] = comprehensive_matches
                    st.session_state['last_processed_file'] = uploaded_file.name
                    st.rerun()
                    
            except Exception as error:
                st.error(f"Error parsing text arrays: {error}")
        
        resume_skills = st.session_state.get('tracked_resume_skills', [])
        
        for skill in skills_list:
            if skill not in resume_skills:
                missing_core_skills.append(skill)
                
        match_index = (len(resume_skills) / len(skills_list)) * 100 if skills_list else 0
        
        st.success("PDF parsing successfully completed against all domain checklist requirements!")
        st.metric("Resume Keyword Consistency Index", f"{match_index:.1f}%")
        st.progress(match_index / 100)
        
        l_col, r_col = st.columns(2)
        with l_col:
            st.write("### ✅ Detected Skills & Tools:")
            if resume_skills:
                for s in resume_skills:
                    st.write(f"- **{s}**")
            else:
                st.caption("*No matches identified in your document yet.*")
                
        with r_col:
            st.write("### ❌ Missing Skills & Tools:")
            if missing_core_skills:
                for s in missing_core_skills:
                    st.write(f"- {s}")
            else:
                st.success("🥇 Perfect match! Your profile hits every roadmap item.")
    else:
        st.session_state['all_resume_matches'] = []
        st.session_state['tracked_resume_skills'] = []
        st.session_state['last_processed_file'] = None
        st.info("Awaiting resume document upload to trigger analysis panels.")

# --- TAB 4: PROGRESS PROFILE METRICS (ENHANCED UI) ---
with tab4:
    st.header("📊 Analytical Competency Dashboard Scorecard")
    st.write(f"Comprehensive evaluation ledger profiling performance benchmarks for **{user_name}**.")
    st.markdown("---")
    
    all_resume_matches = st.session_state.get('all_resume_matches', [])
    consolidated_skills = list(set(manual_skills + all_resume_matches))
    
    total = len(skills_list)
    acquired = len(consolidated_skills)
    remaining = total - acquired
    ratio = (acquired / total) if total > 0 else 0.0
    
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric(label="📘 Syllabus Course Baseline Target", value=total, help="Total required checkpoints")
    with c2:
        st.metric(label="🟢 Verified Competencies Mastered", value=acquired, delta=f"{ratio*100:.1f}% Match")
    with c3:
        st.metric(label="⚠️ Critical Gap Milestones Pending", value=remaining)
        
    st.markdown("### ⚡ Global Development Matrix Index")
    st.progress(ratio)
    
    if ratio >= 0.75:
        st.success("🚀 Exceptional Alignment: Your profile is ready for advanced technical deployment cycles.")
    elif ratio >= 0.40:
        st.warning("⚡ Steady Progression: Intermediate benchmarks cleared. Resolve the remaining gap items in Tab 3.")
    else:
        st.info("📚 Foundations Setup Phase: Review training resources linked in Tab 2 to strengthen your roadmap path.")