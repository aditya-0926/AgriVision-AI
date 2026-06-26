import numpy as np
from PIL import Image
from services.language_service import get_voice_code

def predict_disease(
    image,
    model,
    class_names
):

    img = image.resize((224,224))

    img_array = np.array(img)

    if len(img_array.shape) == 3:
        if img_array.shape[2] == 4:
            img_array = img_array[:,:,:3]

    img_array = img_array / 255.0

    img_array = np.expand_dims(
        img_array,
        axis=0
    )

    prediction = model.predict(
        img_array
    )

    class_index = np.argmax(
        prediction
    )

    confidence = float(
        np.max(prediction) * 100
    )

    disease = class_names[
        class_index
    ]

    return disease, confidence