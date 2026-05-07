import streamlit as st
import math
import time

class CalculatorAgent:
    def __init__(self):
        self.memory = {}
        self.last_result = None
        
    def calculate(self, expression):
        try:
            # Safe evaluation
            safe_dict = {
                'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
                'sqrt': math.sqrt, 'log': math.log10, 'ln': math.log,
                'pi': math.pi, 'e': math.e, 'abs': abs, 'pow': pow
            }
            
            # Replace stored variables
            for key, value in self.memory.items():
                if key in expression:
                    expression = expression.replace(key, str(value))
            
            # Replace last result
            if 'ANS' in expression and self.last_result:
                expression = expression.replace('ANS', str(self.last_result))
            
            result = eval(expression, {"__builtins__": {}}, safe_dict)
            self.last_result = float(result)
            return float(result), None
        except Exception as e:
            return None, str(e)
    
    def store(self, key, value):
        self.memory[key] = value
        return f"✅ Stored {key} = {value}"
    
    def recall(self, key):
        return self.memory.get(key, f"❌ '{key}' not found")
    
    def clear_memory(self):
        self.memory.clear()
        return "🗑️ Memory cleared"
    
    def get_memory(self):
        return self.memory

# Streamlit UI
st.set_page_config(page_title="AI Calculator", page_icon="🧮", layout="wide")

st.title("🤖 AI Calculator Agent")
st.markdown("---")

# Initialize calculator
if 'calc' not in st.session_state:
    st.session_state.calc = CalculatorAgent()
if 'history' not in st.session_state:
    st.session_state.history = []

# Sidebar
with st.sidebar:
    st.header("💾 Memory Management")
    
    # Store variable
    st.subheader("Store Variable")
    col1, col2 = st.columns(2)
    with col1:
        var_name = st.text_input("Variable Name", key="var_name")
    with col2:
        var_value = st.number_input("Value", key="var_value")
    if st.button("💾 Store"):
        if var_name:
            msg = st.session_state.calc.store(var_name, var_value)
            st.success(msg)
    
    # Memory list
    st.subheader("📚 Memory Variables")
    memory = st.session_state.calc.get_memory()
    if memory:
        for key, value in memory.items():
            st.text(f"{key} = {value}")
    else:
        st.info("No variables stored")
    
    if st.button("🗑️ Clear All Memory"):
        msg = st.session_state.calc.clear_memory()
        st.warning(msg)
        st.rerun()
    
    st.subheader("📜 History")
    if st.button("Clear History"):
        st.session_state.history = []
        st.rerun()

# Main area
col1, col2 = st.columns([2, 1])

with col1:
    st.header("🧮 Calculator")
    
    # Input method selection
    input_method = st.radio("Input Method", ["Basic", "Expression", "Advanced Function"], horizontal=True)
    
    if input_method == "Basic":
        col_a, col_op, col_b = st.columns([2, 1, 2])
        with col_a:
            num1 = st.number_input("First Number", key="num1")
        with col_op:
            operation = st.selectbox("Operation", ["+", "-", "*", "/", "^", "%"], key="op")
        with col_b:
            num2 = st.number_input("Second Number", key="num2")
        
        if st.button("Calculate", type="primary"):
            expr = f"{num1} {operation} {num2}"
            result, error = st.session_state.calc.calculate(expr)
            if error:
                st.error(f"❌ Error: {error}")
            else:
                st.success(f"✅ {expr} = {result}")
                st.session_state.history.append({
                    "expression": expr, "result": result, "time": time.strftime("%H:%M:%S")
                })
    
    elif input_method == "Expression":
        expression = st.text_input("Enter Expression:", placeholder="e.g., 2 + 3 * 4, sin(pi/2), sqrt(16)")
        st.caption("💡 Tips: Use 'ANS' for last result, stored variables, pi, e")
        
        if st.button("Evaluate", type="primary"):
            result, error = st.session_state.calc.calculate(expression)
            if error:
                st.error(f"❌ Error: {error}")
            else:
                st.success(f"✅ {expression} = {result}")
                st.session_state.history.append({
                    "expression": expression, "result": result, "time": time.strftime("%H:%M:%S")
                })
    
    else:  # Advanced Function
        func_name = st.selectbox("Function", [
            'sqrt', 'sin', 'cos', 'tan', 'log', 'ln', 'exp', 'abs', 
            'floor', 'ceil', 'factorial', 'radians', 'degrees'
        ])
        value = st.number_input("Value", key="func_value")
        
        if st.button("Apply Function", type="primary"):
            expr = f"{func_name}({value})"
            result, error = st.session_state.calc.calculate(expr)
            if error:
                st.error(f"❌ Error: {error}")
            else:
                st.success(f"✅ {expr} = {result}")
                st.session_state.history.append({
                    "expression": expr, "result": result, "time": time.strftime("%H:%M:%S")
                })
    
    # Last result display
    if st.session_state.calc.last_result:
        st.info(f"📌 Last Result (ANS): {st.session_state.calc.last_result}")

with col2:
    st.header("📜 Calculation History")
    if st.session_state.history:
        for item in reversed(st.session_state.history[-10:]):
            st.text(f"{item['time']} | {item['expression']} = {item['result']}")
    else:
        st.info("No calculations yet")

# Quick examples
st.markdown("---")
st.subheader("🎯 Quick Examples")
cols = st.columns(4)
examples = [
    ("2 + 3 * 4", "2 + 3 * 4"),
    ("sin(pi/2)", "sin(pi/2)"),
    ("sqrt(144)", "sqrt(144)"),
    ("10 ^ 3", "10 ^ 3")
]

for col, (label, expr) in zip(cols, examples):
    if col.button(label):
        result, error = st.session_state.calc.calculate(expr)
        if error:
            st.error(error)
        else:
            st.success(f"{expr} = {result}")
            st.session_state.history.append({
                "expression": expr, "result": result, "time": time.strftime("%H:%M:%S")
            })