from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.preprocessing import image
from tensorflow.keras.optimizers import RMSprop
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense
import os
import tensorflow as tf
import numpy as np

# Define root data directory containing subdirectories
data_dir = "dataset"

# Define image dimensions
img_width, img_height = 150, 150  # Adjust as needed

# Create image data generators
train_datagen = ImageDataGenerator(rescale=1./255, shear_range=0.2, zoom_range=0.2, horizontal_flip=True)
validation_datagen = ImageDataGenerator(rescale=1./255)

# Function to generate data from subdirectories with same name
def data_generator(data_dir, batch_size, class_mode='categorical'):
  all_images = []
  all_labels = []
  for root, _, files in os.walk(data_dir):
    label = os.path.basename(root)  # Extract label from subdirectory name
    if label:  # Skip root directory
      for filename in files:
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):  # Check for image extensions
          img_path = os.path.join(root, filename)
          img = image.load_img(img_path, target_size=(img_width, img_height))
          x = image.img_to_array(img)
          x = np.expand_dims(x, axis=0)  # Add batch dimension
          x /= 255.0  # Rescale
          all_images.append(x)
          all_labels.append(label)
  # Convert data to NumPy arrays
  X_train = np.concatenate(all_images)
  y_train = np.array(all_labels)
  # Use data augmentation for training data
  if class_mode == 'categorical':
    y_train = tf.keras.utils.to_categorical(y_train)  # One-hot encode labels
  return train_datagen.flow(X_train, y_train, batch_size=batch_size, shuffle=True, class_mode=class_mode)

# Train and validation data generators
train_generator = data_generator(os.path.join(data_dir, "train"), batch_size=32)  # Adjust batch size
validation_generator = data_generator(os.path.join(data_dir, "validation"), batch_size=32)

# Define the model architecture (replace with your desired architecture)
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(img_width, img_height, 3)),
    MaxPooling2D(pool_size=(2, 2)),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    Flatten(),
    Dense(128, activation='relu'),
    Dense(len(set([d for _, d in os.walk(os.path.join(data_dir, "train"))][1])), activation='softmax')  # Get unique labels from training subdirectories
])

# Compile the model
model.compile(loss='categorical_crossentropy',
              optimizer=RMSprop(learning_rate=0.001),
              metrics=['accuracy'])

# Train the model
history = model.fit(train_generator,
                    steps_per_epoch=len(train_generator),  # Assuming all training data is used in each epoch
                    epochs=10,  # Adjust number of epochs as needed
                    validation_data=validation_generator,
                    validation_steps=len(validation_generator))  # Assuming all validation data is used

# Save the trained model
model.save('hand_gesture_model.h5')