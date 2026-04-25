class EconomyExpert:
    def __init__(self):
        self.rules = {
            "money_high": 50,
            "money_low": -40,
            "win_round": 20,
            "lose_round": -10,
            "last_round": 100,
            "lose_streak": 30
        }

    def evaluate(self, avg_money, last_result, is_last_round, lose_streak):
        total_points = 0
        details = []

        # 1. Rata-rata Uang Tim
        if avg_money >= 3500:
            total_points += self.rules["money_high"]
            details.append(f"Uang Tim Tinggi (>= $3500): +{self.rules['money_high']}")
        elif avg_money < 2000:
            total_points += self.rules["money_low"]
            details.append(f"Uang Tim Rendah (< $2000): {self.rules['money_low']}")
        else:
            details.append("Uang Tim Normal ($2000 - $3499): 0")

        # 2. Hasil Ronde Sebelumnya
        if last_result == "menang":
            total_points += self.rules["win_round"]
            details.append(f"Ronde Sebelumnya Menang: +{self.rules['win_round']}")
        else:
            total_points += self.rules["lose_round"]
            details.append(f"Ronde Sebelumnya Kalah: {self.rules['lose_round']}")

        # 3. Status Pertandingan
        if is_last_round:
            total_points += self.rules["last_round"]
            details.append(f"Ronde Terakhir (Match Point): +{self.rules['last_round']}")

        # 4. Kekalahan Beruntun
        if lose_streak >= 3:
            total_points += self.rules["lose_streak"]
            details.append(f"Kekalahan Beruntun (>= 3): +{self.rules['lose_streak']}")

        # Penentuan Keputusan
        if total_points >= 60:
            decision = "Full Buy"
            recommendation = "AK-47/M4, Kevlar + Helmet, Defuse Kit, & Full Granat."
            color = "#ff6b35"  # Orange/MVP
        elif 10 <= total_points < 60:
            decision = "Force Buy"
            recommendation = "SMG (MP9/MAC-10) atau Galil/FAMAS + Kevlar."
            color = "#f0b429"  # Gold
        else:
            decision = "Full Eco"
            recommendation = "Jangan belanja. Gunakan pistol gratis (Glock/USP)."
            color = "#9e9e9e"  # Silver/Grey

        return {
            "total_points": total_points,
            "decision": decision,
            "recommendation": recommendation,
            "color": color,
            "details": details
        }
