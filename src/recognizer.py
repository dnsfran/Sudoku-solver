import cv2
import pytesseract
import utils

class Recognizer:
    def __init__(self, image_path):
        self.image_path = image_path
        self.grid = None

    def preprocess_image(self,threshflag):
        # Load the image
        if self.image_path is None or not self.image_path.strip():
            raise ValueError("Image path is empty")
        image = cv2.imread(self.image_path, cv2.IMREAD_GRAYSCALE)
        # Apply binary thresholding to preprocess the image
        if threshflag:
            _, thresh = cv2.threshold(image, 128, 255, cv2.THRESH_BINARY_INV)
        else:
            thresh = image
        return thresh

    def extract_grid(self):
        # Preprocess the image
        preprocessed_image = self.preprocess_image(threshflag=True)
        
        # Find contours in the image
        contours, _ = cv2.findContours(preprocessed_image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Assume the largest contour is the Sudoku grid
        largest_contour = max(contours, key=cv2.contourArea)
        
        # Get the bounding box of the largest contour
        x, y, w, h = cv2.boundingRect(largest_contour)
        
        # Extract the grid from the image
        grid_image = preprocessed_image[y:y+h, x:x+w]
        
        # Resize the grid image to 450x450 pixels (9*50)
        grid_image = cv2.resize(grid_image, (450, 450))
        
        self.grid = [[0 for _ in range(9)] for _ in range(9)]

        # Recognize numbers in the grid
        self.recognize_numbers(grid_image)

        # Perform a second search without thresholding
        original_image = self.preprocess_image(threshflag=False)
        original_grid_image = original_image[y:y+h, x:x+w]
        original_grid_image = cv2.resize(original_grid_image, (450, 450))
        #self.recognize_numbers(original_grid_image)

        return self.grid

    def recognize_numbers(self, image):
        # Use Tesseract to recognize numbers
        config = "--psm 8"  # Treat the image as a single word
        for row in range(9):
            for col in range(9):
                if self.grid[row][col] == 0:
                    
                    # Extract the cell image (this is a placeholder, actual implementation needed)

                    cell_image = image[row*50:(row+1)*50, col*50:(col+1)*50]
                    
                    pytesseract.pytesseract.tesseract_cmd = r'C:/Users/Denis/AppData/Local/Programs/Tesseract-OCR/tesseract.exe'

                    number = pytesseract.image_to_string(cell_image, config=config, output_type=pytesseract.Output.STRING)
                    nb = utils.getdigit(number)
                    if nb != 0:
                        self.grid[row][col] = nb
        print(self.grid)

    def get_grid(self):
        return self.grid