from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def fmt(x, decimals=2):
    """Format angka jadi rapi, contoh 0.2500 -> 0.25"""
    return f"{x:.{decimals}f}".rstrip("0").rstrip(".")

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", errors=None, ia="", st="")

@app.route("/result", methods=["POST"])
def result():
    ia_str = request.form.get("interarrival", "").strip()
    st_str = request.form.get("service", "").strip()

    errors = []

    # validasi kosong
    if not ia_str:
        errors.append("Waktu antar kedatangan tidak boleh kosong.")
    if not st_str:
        errors.append("Waktu pelayanan tidak boleh kosong.")

    # validasi angka (>0)
    interarrival = None
    service_time = None

    if ia_str:
        try:
            interarrival = float(ia_str.replace(",", "."))
            if interarrival <= 0:
                errors.append("Waktu antar kedatangan harus lebih dari 0.")
        except:
            errors.append("Waktu antar kedatangan harus berupa angka (contoh: 4).")

    if st_str:
        try:
            service_time = float(st_str.replace(",", "."))
            if service_time <= 0:
                errors.append("Waktu pelayanan harus lebih dari 0.")
        except:
            errors.append("Waktu pelayanan harus berupa angka (contoh: 3).")

    if errors:
        return render_template("index.html", errors=errors, ia=ia_str, st=st_str)

    # =========================
    # HITUNG M/M/2 (sesuai tugas)
    # =========================
    c = 2  # jumlah pelayan M/M/2

    # λ dan μ nilai asli
    lam_raw = 1 / interarrival
    mu_raw = 1 / service_time

    # dibulatkan 2 angka (sesuai permintaan kamu)
    lam = round(lam_raw, 2)
    mu = round(mu_raw, 2)

    # ρ = λ/(2μ)
    rho = lam / (c * mu)
    rho_round = round(rho, 2)

    # W = 1/(μ - λ/2)
    mu_minus_lam_over2 = (mu - lam/2)
    W = 1 / mu_minus_lam_over2
    W_round = round(W, 2)

    # Wq = λ^2 / [2μ(μ - λ/2)]
    lam_sq = lam**2
    den_wq = 2 * mu * mu_minus_lam_over2
    Wq = lam_sq / den_wq
    Wq_round = round(Wq, 2)

    steps = {
        "interarrival": interarrival,
        "service_time": service_time,
        "c": c,

        "lam_raw": lam_raw,
        "mu_raw": mu_raw,
        "lam": lam,
        "mu": mu,

        "rho": rho,
        "rho_round": rho_round,

        "mu_minus_lam_over2": mu_minus_lam_over2,
        "W": W,
        "W_round": W_round,

        "lam_sq": lam_sq,
        "den_wq": den_wq,
        "Wq": Wq,
        "Wq_round": Wq_round,
    }

    return render_template("result.html", steps=steps, fmt=fmt)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
