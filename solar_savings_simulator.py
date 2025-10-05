def calculate_solar_output(area_sqm, efficiency=0.18, sunlight_hours=5):
    return area_sqm * efficiency * sunlight_hours * 30  # kWh per month

def calculate_cost_savings(kwh, electricity_rate=7.0):
    return kwh * electricity_rate

def calculate_co2_savings(kwh, emission_factor=0.82):
    return kwh * emission_factor

def main():
    print("🌞 Solar Savings Simulator 🌞")
    print("--------------------------------")

    area = float(input("Enter your rooftop solar panel area (in m²): "))
    efficiency = float(input("Enter panel efficiency (0.15-0.22 recommended): "))
    sunlight_hours = float(input("Average sunlight hours per day: "))

    monthly_output = calculate_solar_output(area, efficiency, sunlight_hours)
    savings = calculate_cost_savings(monthly_output)
    co2_reduction = calculate_co2_savings(monthly_output)

    print(f"\nEstimated Monthly Solar Energy Production: {monthly_output:.2f} kWh")
    print(f"Estimated Monthly Electricity Cost Savings: ₹{savings:.2f}")
    print(f"Estimated Monthly CO₂ Reduction: {co2_reduction:.2f} kg")

    if monthly_output < 100:
        print("💡 Suggestion: Consider adding more panels or improving panel efficiency.")
    else:
        print("🌿 Great! Your solar setup significantly reduces emissions and electricity cost.")

    yearly_output = monthly_output * 12
    yearly_savings = savings * 12
    yearly_co2 = co2_reduction * 12

    print(f"\nYearly Solar Energy Production: {yearly_output:.2f} kWh")
    print(f"Yearly Electricity Cost Savings: ₹{yearly_savings:.2f}")
    print(f"Yearly CO₂ Reduction: {yearly_co2:.2f} kg")
    print("\n🌍 Investing in solar energy is a step toward a cleaner planet!")

if __name__ == "__main__":
    main()
