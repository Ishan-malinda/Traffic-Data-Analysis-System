import tkinter as tk


class HistogramApp:
    def __init__(self, traffic_data, date):
        """
        Initializes the histogram application with the traffic data and selected date.
        """
        self.traffic_data = traffic_data
        self.date = date
        self.root = tk.Tk()
        self.canvas = None

    def setup_window(self):
        """
        Sets up the Tkinter window and canvas for the histogram.
        """
        self.root.title(f"Histogram of Vehicle Frequency per Hour ({self.date})")
        self.root.geometry("1100x470")
        self.canvas = tk.Canvas(self.root, width=1100, height=470, bg="white")
        self.canvas.pack()

    def draw_histogram(self):
        """
        Draws the histogram with axes, labels, and bars.
        """
        line = 420

        # Draw the x-axis
        self.canvas.create_line(50, line, 1050, line, fill="black", width=3)

        # Example data for heights
        vehicle_data_elm = self.traffic_data["elm"]
        vehicle_data_hanley = self.traffic_data["hanley"]

        # Determine the highest traffic data
        max_traffic = max(max(vehicle_data_elm, default=0), max(vehicle_data_hanley, default=0))

        # Set a scaling factor based on the highest traffic data
        scale_factor = 3
        if max_traffic <= 10:  # If the highest traffic data is 10 or less, scale up
            scale_factor = 40  # You can adjust this multiplier for larger scaling

        x2 = 40
        gap = 24
        for hour in range(24):
            gap += 42
            # Green bar for Elm Avenue/Rabbit Road
            x1 = x2 + 10
            y1 = line - (vehicle_data_elm[hour] * scale_factor)
            x2 = x1 + 16
            y2 = line
            self.canvas.create_rectangle(x1, y1, x2, y2, fill="light green", outline="black")
            self.canvas.create_text(x1 + 8, y1 - 10, text=str(vehicle_data_elm[hour]), font=("Arial Bold", 7), fill="green")

            # Red bar for Hanley Highway/Westway
            y1 = line - (vehicle_data_hanley[hour] * scale_factor)
            x1 = x2
            x2 = x1 + 16
            self.canvas.create_rectangle(x1, y1, x2, y2, fill="salmon", outline="black")
            self.canvas.create_text(x1 + 8, y1 - 10, text=str(vehicle_data_hanley[hour]), font=("Arial Bold", 7), fill="red")

            # Hour markers
            self.canvas.create_text(gap, 430, text=f"{hour:02d}", font=("Arial Bold", 8), fill="black")

        # Add labels and title
        histogram_title = f"Histogram of Vehicle Frequency per Hour ({self.date})"
        self.canvas.create_text(296, 30, text=histogram_title, font=("Arial Bold", 14), fill="black")
        self.canvas.create_text(550, 450, text="Hours (00:00 to 24:00)", font=("Arial", 11), fill="black")

    def add_legend(self):
        """
        Adds a legend to the histogram to indicate which bar corresponds to which junction.
        """
        self.canvas.create_text(145, 58, text="Elm Avenue/Rabbit Road", font=("Arial", 10), fill="black")
        self.canvas.create_text(148, 78, text="Hanley Highway/Westway", font=("Arial", 10), fill="black")
        self.canvas.create_rectangle(50, 50, 65, 65, fill="light green", outline="black")
        self.canvas.create_rectangle(50, 70, 65, 85, fill="salmon", outline="black")

    def run(self):
        """
        Runs the Tkinter main loop to display the histogram.
        """
        self.setup_window()
        self.draw_histogram()
        self.add_legend()
        self.root.mainloop()

# Task E: Code Loops to Handle Multiple CSV Files
class MultiCSVProcessor:
    def __init__(self, traffic_data, date, histogram_app):
        """
        Initializes the application for processing multiple CSV files.
        """
        self.traffic_data = traffic_data
        self.date = date
        self.histogram_app = histogram_app

    def load_csv_file(self):
        """
        Loads a new CSV file and processes its data.
        """
        from cw_a_b_c import main
        self.clear_previous_data()
        main()  # Calls the main program to process a new file

    def clear_previous_data(self):
        """
        Clears data from the previous run to process a new dataset.
        """
        # Clear data stored in traffic_data
        self.traffic_data["elm"].clear()
        self.traffic_data["hanley"].clear()

        # Check if histogram_app exists and its root is still valid
        if hasattr(self, 'histogram_app') and self.histogram_app.root:
            try:
                self.histogram_app.root.destroy()  # Clears the Tkinter window
            except tk.TclError:
                pass
    def handle_user_interaction(self):
        """
        Handles user input for processing multiple files.
        """
        while True:
            yORn = input("\nDo you want to load another dataset (Y or N): ")
            if yORn.lower() == 'y':
                self.load_csv_file()
                return
            elif yORn.lower() == 'n':
                print("\nEnding Program\nThank you!")
                exit()
            else:
                print('Please Enter "Y" or "N"')

    def process_files(self):
        """
        Main loop for handling multiple CSV files until the user decides to quit.
        """
        self.handle_user_interaction()


