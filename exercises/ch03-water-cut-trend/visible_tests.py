expect(classify_wc_trend([0.10, 0.11, 0.12, 0.13]), "Stable",
       name="slowly rising series → Stable")
expect(classify_wc_trend([0.10, 0.13, 0.16, 0.20]), "Rising",
       name="moderate rise → Rising")
expect(classify_wc_trend([0.10, 0.20, 0.32, 0.50]), "Rapid",
       name="steep rise → Rapid")
expect(classify_wc_trend([0.5, 0.5, 0.5]), "Stable",
       name="flat series → Stable")
