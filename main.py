import tkinter as tk
from tkinter import filedialog, messagebox
from asammdf import MDF
import matplotlib.pyplot as plt
import mplcursors

# ==========================================
# [설정] 신호 매핑 정보 (보안 및 범용성)
# ==========================================
# 사용자는 본인의 CANDB 환경에 맞춰 'CANDB Signal Name' 부분을 수정하세요.
SIGNAL_CONFIG = {
    "Title1": {
        "SigTitle1": "CANDB Signal Name1", # 상세 설명 (예: SOC)
        "SigTitle2": "CANDB Signal Name2", # 상세 설명 (예: Current)
        "SigTitle3": "CANDB Signal Name3"  # 상세 설명 (예: Voltage)
    },
    "Title2": {
        "SigTitle1": "CANDB Signal Name1", # 상세 설명 (예: Relay)
        "SigTitle2": "CANDB Signal Name2"  # 상세 설명 (예: Wakeup)
    }
}

def get_mdf_data(mdf_obj, signal_names):
    extracted_data = {}
    missing_signals = []
    for sig_name in signal_names:
        try:
            extracted_data[sig_name] = mdf_obj.get(sig_name)
        except Exception:
            missing_signals.append(sig_name)
    if missing_signals:
        print(f"경고: 다음 신호를 찾을 수 없습니다 -> {', '.join(missing_signals)}")
        return None
    return extracted_data

def create_figure_1(mdf, file_name):
    cfg = SIGNAL_CONFIG["Title1"]
    signals = list(cfg.values())
    data = get_mdf_data(mdf, signals)
    if not data: return 

    fig = plt.figure(num=f"{list(SIGNAL_CONFIG.keys())[0]} - {file_name}", figsize=(12, 8))
    gs = fig.add_gridspec(2, 2)
    
    # Subplot 1
    ax1 = fig.add_subplot(gs[0, :])
    line1, = ax1.plot(data[cfg["SigTitle1"]].timestamps, data[cfg["SigTitle1"]].samples, color='blue', label=f"{list(cfg.keys())[0]}")
    ax1.set_title(f"{list(SIGNAL_CONFIG.keys())[0]} Analysis", fontsize=12, fontweight='bold')
    ax1.grid(True, alpha=0.5); ax1.legend(loc='upper right')

    # Subplot 2
    ax2 = fig.add_subplot(gs[1, 0], sharex=ax1) 
    line2, = ax2.plot(data[cfg["SigTitle2"]].timestamps, data[cfg["SigTitle2"]].samples, color='red', label=f"{list(cfg.keys())[1]}")
    ax2.set_title(f"{list(cfg.keys())[1]} View", fontsize=11)
    ax2.grid(True, alpha=0.5); ax2.legend(loc='upper right')

    # Subplot 3
    ax3 = fig.add_subplot(gs[1, 1], sharex=ax1) 
    line3, = ax3.plot(data[cfg["SigTitle3"]].timestamps, data[cfg["SigTitle3"]].samples, color='green', label=f"{list(cfg.keys())[2]}")
    ax3.set_title(f"{list(cfg.keys())[2]} View", fontsize=11)
    ax3.grid(True, alpha=0.5); ax3.legend(loc='upper right')

    fig.tight_layout(rect=[0, 0.03, 1, 0.95])
    cursor = mplcursors.cursor([line1, line2, line3], multiple=True) 
    @cursor.connect("add")
    def on_add(sel):
        sel.annotation.set_text(f"T: {sel.target[0]:.2f}s\nVal: {sel.target[1]:.2f}")

def create_figure_2(mdf, file_name):
    cfg = SIGNAL_CONFIG["Title2"]
    signals = list(cfg.values())
    data = get_mdf_data(mdf, signals)
    if not data: return

    fig, (ax1, ax2) = plt.subplots(2, 1, num=f"{list(SIGNAL_CONFIG.keys())[1]} - {file_name}", figsize=(10, 6), sharex=True)
    
    line1, = ax1.step(data[cfg["SigTitle1"]].timestamps, data[cfg["SigTitle1"]].samples, where='post', color='#ff7f0e', label=f"{list(cfg.keys())[0]}")
    ax1.set_title(f"{list(cfg.keys())[0]} Status", fontsize=12)
    ax1.grid(True, alpha=0.5); ax1.legend(loc='upper right')

    line2, = ax2.step(data[cfg["SigTitle2"]].timestamps, data[cfg["SigTitle2"]].samples, where='post', color='#2ca02c', label=f"{list(cfg.keys())[1]}")
    ax2.set_title(f"{list(cfg.keys())[1]} Status", fontsize=12)
    ax2.set_xlabel("Time [s]")
    ax2.grid(True, alpha=0.5); ax2.legend(loc='upper right')
    
    fig.tight_layout(rect=[0, 0.03, 1, 0.97])
    cursor = mplcursors.cursor([line1, line2], multiple=True)
    @cursor.connect("add")
    def on_add(sel):
        sel.annotation.set_text(f"T: {sel.target[0]:.2f}s\nVal: {int(sel.target[1])}")

def load_and_analyze():
    file_path = filedialog.askopenfilename(title="Select MF4 File", filetypes=[("MDF4 Files", "*.mf4")])
    if not file_path: return
    file_name = file_path.split('/')[-1]
    try:
        mdf = MDF(file_path)
        create_figure_1(mdf, file_name)
        create_figure_2(mdf, file_name)
        plt.show()
        mdf.close()
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    root.title("CANoe MF4 Analyzer")
    root.geometry("350x180")
    tk.Label(root, text="MF4 Data Visualizer", font=("Arial", 12, "bold")).pack(pady=15)
    tk.Button(root, text="🚀 Load File & Analyze", command=load_and_analyze, width=25, height=2, bg="#f0f0f0").pack(pady=10)
    root.mainloop()
