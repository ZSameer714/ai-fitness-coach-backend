class BMIService:

    def calculate(self, weight, height):

        bmi = weight / ((height / 100) ** 2)

        if bmi < 18.5:
            category = "Underweight"

        elif bmi < 25:
            category = "Normal"

        elif bmi < 30:
            category = "Overweight"

        else:
            category = "Obese"

        return bmi, category