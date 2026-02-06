from flask import Flask, request, render_template, send_from_directory
import os
from working_generator import WorkingImageGenerator

app = Flask(__name__)

# Initialize generator
generator = WorkingImageGenerator()
generator.load_model()

@app.route('/', methods=['GET', 'POST'])
def index():
    images = []
    if request.method == 'POST':
        prompt = request.form['prompt']
        num_images = int(request.form.get('num_images', 1))
        filenames = generator.generate_images(prompt, num_images)
        if filenames:
            images = filenames
    return render_template('index.html', images=images)

@app.route('/generated_images/<filename>')
def serve_image(filename):
    return send_from_directory('generated_images', filename)

if __name__ == '__main__':
    app.run(debug=True)