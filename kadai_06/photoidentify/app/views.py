from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.vgg16 import preprocess_input
import numpy as np
import os
from django.conf import settings
from tensorflow.keras.applications.imagenet_utils import decode_predictions

model = load_model('vgg16.h5')

classes = ['cat', 'dog', 'bird']

def index(request):
    image_url = None
    result = None

    if request.method == 'POST' and request.FILES.get('image'):
        uploaded_image = request.FILES['image']

        fs = FileSystemStorage()
        filename = fs.save(uploaded_image.name, uploaded_image)
        image_url = fs.url(filename)

        img_path = os.path.join(settings.MEDIA_ROOT, filename)
        img = image.load_img(img_path, target_size=(224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = preprocess_input(img_array)

        prediction = model.predict(img_array)
        result = decode_predictions(prediction, top=5)[0]

    return render(request, 'index.html', {
        'image_url': image_url,
        'result': result
    })