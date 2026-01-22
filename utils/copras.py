def normalisasi(vendors, criteria_type):
    """
    Normalisasi data berdasarkan tipe kriteria (cost / benefit)
    """
    normalized = []

    for key in ["biaya", "kualitas", "waktu", "reputasi"]:
        values = [v[key] for v in vendors]

        if criteria_type[key] == "benefit":
            max_val = max(values)
            for v in vendors:
                v[key] = v[key] / max_val if max_val != 0 else 0
        else:  # cost
            min_val = min(values)
            for v in vendors:
                v[key] = min_val / v[key] if v[key] != 0 else 0

    return vendors


def hitung_copras(vendors, weights):
    """
    Fungsi utama perhitungan COPRAS
    """

    # Tipe kriteria
    criteria_type = {
        "biaya": "cost",
        "kualitas": "benefit",
        "waktu": "cost",
        "reputasi": "benefit"
    }

    # Salin data agar tidak merusak data asli
    vendors_copy = []
    for v in vendors:
        vendors_copy.append(v.copy())

    # Normalisasi
    vendors_norm = normalisasi(vendors_copy, criteria_type)

    results = []

    for v in vendors_norm:
        basic_score = (
            v["biaya"] * weights["biaya"] +
            v["kualitas"] * weights["kualitas"] +
            v["waktu"] * weights["waktu"] +
            v["reputasi"] * weights["reputasi"]
        )

        final_score = basic_score * v["complexity"]

        results.append({
            "name": v["name"],
            "biaya": round(v["biaya"], 4),
            "kualitas": round(v["kualitas"], 4),
            "waktu": round(v["waktu"], 4),
            "reputasi": round(v["reputasi"], 4),
            "complexity": v["complexity"],
            "basic_score": round(basic_score, 4),
            "final_score": round(final_score, 4)
        })

    # Sorting ranking (descending)
    results.sort(key=lambda x: x["final_score"], reverse=True)

    return results
