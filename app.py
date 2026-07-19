import streamlit as st

st.set_page_config(page_title="حاسبة معدل جامعة الإسكندرية الدقيقة", page_icon="🎓", layout="centered")

st.title("🎓 حاسبة المعدل التراكمي (GPA) الرسمية")
st.subheader("مُطابقة للائحة الساعات المعتمدة - جامعة الإسكندرية")
st.write("---")

# جدول النقاط الرسمي المستخرج من شهادتك
grades_points = {
    "A": 4.000,
    "-A": 3.666,
    "B+": 3.333,
    "B": 3.000,
    "-B": 2.666,
    "C+": 2.333,
    "C": 2.000,
    "-C": 1.666,
    "D+": 1.333,
    "D": 1.000,
    "F": 0.000,
    "غياب": 0.000
}

if 'courses' not in st.session_state:
    st.session_state.courses = []

with st.form(key='alex_course_form', clear_on_submit=True):
    st.markdown("### ➕ إضافة مقرر دراسي")
    col1, col2 = st.columns(2)
    
    with col1:
        course_name = st.text_input("اسم المقرر (اختياري)", placeholder="مثال: استدلال إحصائي")
        course_hours = st.number_input("عدد الساعات المعتمدة (ضع 0 لمواد مثل قضايا مجتمعية)", min_value=0, max_value=8, value=3)
        
    with col2:
        is_pass_fail = st.radio("هل المقرر مادة مقاصة (Pass)؟", ["لا", "نعم"])
        course_grade = st.selectbox("التقدير (Grade)", list(grades_points.keys()), index=4) # افتراضي B
        
    submit_button = st.form_submit_button(label="إدراج المقرر في الحساب")

if submit_button:
    name = course_name.strip() if course_name.strip() != "" else f"مقرر {len(st.session_state.courses) + 1}"
    
    st.session_state.courses.append({
        "name": name,
        "hours": course_hours,
        "is_pass": is_pass_fail == "نعم",
        "grade": course_grade
    })
    st.toast(f"تمت إضافة {name}!")

if st.session_state.courses:
    st.markdown("### 📋 جدول المواد المدرجة")
    
    table_data = []
    total_hours_for_gpa = 0
    total_points = 0
    total_earned_hours = 0
    
    for c in st.session_state.courses:
        if c['is_pass']:
            points_str = "استثناء مقاصة"
            total_earned_hours += c['hours']
            add_to_gpa = "لا"
        elif c['hours'] == 0:
            points_str = "0.000"
            add_to_gpa = "لا يضاف"
        else:
            pts = grades_points[c['grade']]
            points_str = f"{pts:.3f}"
            add_to_gpa = "نعم"
            total_hours_for_gpa += c['hours']
            total_points += (pts * c['hours'])
            if c['grade'] not in ["F", "غياب"]:
                total_earned_hours += c['hours']
                
        table_data.append({
            "المقرر": c['name'],
            "الساعات": c['hours'],
            "التقدير": c['grade'],
            "النقاط المستحقة": points_str,
            "يضاف للتراكمي؟": add_to_gpa
        })
        
    st.table(table_data)
    
    if st.button("🗑️ تفريغ الجدول والبدء من جديد"):
        st.session_state.courses = []
        st.rerun()
        
    st.write("---")
    st.markdown("### 📊 خلاصة التقييم التراكمي")
    
    if total_hours_for_gpa > 0:
        gpa = total_points / total_hours_for_gpa
        
        c1, c2, c3 = st.columns(3)
        c1.metric(label="النقاط التراكمية (GPA)", value=f"{gpa:.4f}")
        c2.metric(label="الساعات المكتسبة", value=total_earned_hours)
        c3.metric(label="ساعات المعدل", value=total_hours_for_gpa)
        
        if gpa < 2.000:
            st.error(f"🚨 المعدل التراكمي الحسابي {gpa:.4f} أقل من 2.000. النظام يسجل حالة إنذار أكاديمي.")
        else:
            st.success(f"✅ الوضع الأكاديمي: مستقر وتجاوز حد الإنذارات.")
    else:
        st.info("لم يتم حساب نقاط تراكمية بعد (المواد المضافة حالياً ساعاتها 0 أو مقاصة).")
