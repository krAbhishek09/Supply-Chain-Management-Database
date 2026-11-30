import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# Directories
train_dir = 'C://Users//Hp//OneDrive//Desktop//final_project//train'
val_dir = 'C://Users//Hp//OneDrive//Desktop//final_project//val'

# Image Data Generator with Augmentation
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=40,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest'
)

val_datagen = ImageDataGenerator(rescale=1./255)

train_generator = train_datagen.flow_from_directory(
    train_dir,
    target_size=(150, 150),
    batch_size=32,
    class_mode='binary'
)

val_generator = val_datagen.flow_from_directory(
    val_dir,
    target_size=(150, 150),
    batch_size=32,
    class_mode='binary'
)


model = models.Sequential([
    layers.Conv2D(32, (3, 3), activation='relu', input_shape=(150, 150, 3)),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(128, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(128, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Flatten(),
    layers.Dense(512, activation='relu'),
    layers.Dense(1, activation='sigmoid')
])

model.compile(loss='binary_crossentropy',
              optimizer='adam',
              metrics=['accuracy'])

history = model.fit(
    train_generator,
    steps_per_epoch=100,
    epochs=30,
    validation_data=val_generator,
    validation_steps=50
)
test_dir = 'C://Users//Hp//OneDrive//Desktop//final_project//test'

test_datagen = ImageDataGenerator(rescale=1./255)
test_generator = test_datagen.flow_from_directory(
    test_dir,
    target_size=(150, 150),
    batch_size=32,
    class_mode='binary'
)

test_loss, test_acc = model.evaluate(test_generator, steps=50)
print('Test accuracy:', test_acc)
model.save('final_model.h5')
print('model saved successfully')


validation_dataset.class_indices

dir_path = 'new'

'''
for i in os.listdir(dir_path):
    img = image.load_img(dir_path)
    plt.imshow(img)
    plt.show()

    X = image.img_to_array(img)
    X= np.expand_dims (X, axis =0)

    images = np.vstack([X]) 
    val = model.predict(images)

    if val == 0:

        print("left")

    else:

        print("right")
        
 '''
#############
model = tf.keras.models.load_model('final_model.h5')
dir_path = 'C://Users//Hp//OneDrive//Desktop//final_project//new'
import os
from tensorflow.keras.preprocessing import image 
import matplotlib.pyplot as plt
import numpy as np 
# Ensure the directory exists and has the correct permissions
if not os.path.exists(dir_path):
    print(f"Directory {dir_path} does not exist.")
else:
    # Iterate over each image file in the directory
    for img_name in os.listdir(dir_path):
        img_path = os.path.join(dir_path, img_name)  # Construct full path to the image

        try:
            # Load and display the image
            img = image.load_img(img_path, target_size=(150, 150), color_mode='rgb')  # Ensure target size and color mode
            plt.imshow(img)
            plt.show()

            # Convert the image to array and prepare it for prediction
            X = image.img_to_array(img)
            X = np.expand_dims(X, axis=0)
            images = np.vstack([X]) 

            # Make prediction
            val = model.predict(images)

            # Interpret the prediction
            gesture = np.argmax(val, axis=1)[0]
            if gesture == 0:
                print(f"{img_name}: left")
            else:
                print(f"{img_name}: right")

        except PermissionError as e:
            print(f"PermissionError: {e} - {img_name}")
        except Exception as e:
            print(f"Error: {e} - {img_name}")









