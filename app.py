import gradio as gr

def pump_power(flow_rate, head, efficiency, density=1000):
    """
    flow_rate: m3/hr
    head: meters
    efficiency: %
    density: kg/m3 (default water = 1000)
    """
    g = 9.81
    # Convert flow rate from m3/hr to m3/s
    Q = flow_rate / 3600  
    
    eta = efficiency / 100  # convert % to decimal
    if eta <= 0 or eta > 1:
        return "Efficiency must be between 0 and 100%"
    
    power_kw = (density * g * Q * head) / (eta * 1000)
    return f"Pump Power: {power_kw:.2f} kW"

with gr.Blocks() as demo:
    gr.Markdown("## 🛠 Pump Power Calculator")
    
    with gr.Row():
        flow = gr.Number(label="Flow Rate (m³/hr)", value=50)
        head = gr.Number(label="Head (m)", value=30)
    
    with gr.Row():
        eff = gr.Number(label="Efficiency (%)", value=70)
        dens = gr.Number(label="Density (kg/m³)", value=1000)
    
    output = gr.Textbox(label="Result")
    
    calc_btn = gr.Button("Calculate Power")
    calc_btn.click(fn=pump_power, inputs=[flow, head, eff, dens], outputs=output)

demo.launch()
