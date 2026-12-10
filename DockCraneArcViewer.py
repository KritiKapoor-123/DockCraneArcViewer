import tkinter as tk
import math


class DockCraneArcViewer(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Dock Crane Arc Viewer [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        self.crane_angle = tk.IntVar(value=45)  # degrees

        self._build_ui()
        self._redraw_canvas()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(header, text="Dock Crane Arc Viewer Lab",
                 font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8").pack(anchor="w")
        tk.Label(header,
                 text="Rotate the crane boom arm and check for collision alerts inside restricted drop zones.",
                 font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8").pack(anchor="w")

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        container = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1)
        container.pack(side=tk.LEFT, padx=(0, 16), pady=10)

        self.canvas = tk.Canvas(container, width=440, height=360, bg="#FFFFFF", highlightthickness=0)
        self.canvas.pack(padx=12, pady=12)

        right_panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, width=300)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=10)
        right_panel.pack_propagate(False)

        tk.Label(right_panel, text="Crane Controls",
                 font=("Segoe UI", 11, "bold"), fg="#1E293B", bg="white").pack(anchor="w", padx=16, pady=16)

        slider_box = tk.Frame(right_panel, bg="#F8FAFC", relief=tk.SOLID, bd=1, padx=12, pady=12)
        slider_box.pack(fill=tk.X, padx=16, pady=(0, 16))

        tk.Label(slider_box, text="Boom Angle (Degrees):",
                 font=("Segoe UI", 9, "bold"), fg="#475569", bg="#F8FAFC").pack(anchor="w", pady=(0, 4))
        tk.Scale(slider_box, from_=0, to=180, orient=tk.HORIZONTAL,
                 variable=self.crane_angle,
                 command=lambda _: self._redraw_canvas(),
                 bg="#F8FAFC", font=("Segoe UI", 9)).pack(fill=tk.X)

        self.status_lbl = tk.Label(right_panel, text="Status: Clear.",
                                   font=("Segoe UI", 9, "bold"), fg="#10B981", bg="white",
                                   wraplength=260, justify="left")
        self.status_lbl.pack(anchor="w", padx=16, pady=10)

    def _redraw_canvas(self):
        c = self.canvas
        c.delete("all")

        cx, cy = 220, 300  # Crane base
        angle = self.crane_angle.get()

        # Restricted Danger Zone Area (Angles between 90 and 135)
        c.create_arc(cx - 150, cy - 150, cx + 150, cy + 150,
                     start=90, extent=45, fill="#FEE2E2", outline="#EF4444")
        c.create_text(cx + 80, cy - 80, text="Restricted Zone",
                      font=("Segoe UI", 8, "bold"), fill="#991B1B")

        # Crane Boom Line
        rad = math.radians(angle)
        bx = cx + int(140 * math.cos(rad))
        by = cy - int(140 * math.sin(rad))
        c.create_line(cx, cy, bx, by, fill="#1E293B", width=6)
        c.create_oval(cx - 8, cy - 8, cx + 8, cy + 8, fill="#3B82F6")

        if 90 <= angle <= 135:
            self.status_lbl.config(
                text=f"Boom Angle: {angle}°\n⚠️ COLLISION ALERT! Inside restricted zone.",
                fg="#EF4444")
        else:
            self.status_lbl.config(
                text=f"Boom Angle: {angle}°\nClearance OK.", fg="#10B981")


if __name__ == "__main__":
    DockCraneArcViewer().mainloop()
