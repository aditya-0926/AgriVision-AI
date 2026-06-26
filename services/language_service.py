def get_voice_code(language):
    codes = {
        "English": "en",
        "Hindi": "hi",
        "Marathi": "mr"
    }

    return codes.get(language, "en")


def get_voice_text(language, disease):
    if language == "Hindi":
        return (
            f"फसल में {disease} बीमारी का पता चला है। "
            "कृपया सुझाए गए उपचार और बचाव के उपायों का पालन करें।"
        )

    elif language == "Marathi":
        return (
            f"पिकामध्ये {disease} हा रोग आढळला आहे. "
            "कृपया सुचवलेले उपचार आणि प्रतिबंधक उपाय करा."
        )

    else:
        return (
            f"Disease detected: {disease}. "
            "Please follow the recommended treatment and prevention measures."
        )