# created by Nurra Bubshait 202104542 / Zahra Naser 202109513 ---- section 01

import PySimpleGUI as sg
import socket

def main():
    # the layout of the GUI
    layout = [
        [sg.Text("Enter your name:", size=(15, 1)), sg.InputText()],
        [sg.Text("Select an option:", size=(15, 1)), sg.Combo(['Arrived Flights', 'Delayed flights', 'All flights coming from a specific city', 'Details of a particular flight'], key='option', readonly=True)],
        [sg.Button("OK"), sg.Button("Exit")]
    ]

    # Create the window
    window = sg.Window("Flight information", layout)

    # connection with server
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as ss:
        IP = "127.0.0.1"
        PORT = 4011
        try: 
            ss.connect((IP, PORT))
        except:
            sg.PopupError("Cannot connect to the server")
            exit()

        try: 
           while True:
                # Read values from the window
                event, values = window.read()

                user_input = values[0]
                if values[0] == "":
                    user_input = "anonymous"

                # If Exit button is clicked, send the exit command to the server and break the loop
                if event == "Exit":
                    if user_input == "":
                        user_input = "anonymous"

                    m = "5"
                    m = m.encode("utf-8")
                    ss.sendall(m)
                    break

                selected_option = values['option']

                # SEND TO SERVER
                m_user_input = user_input.encode("utf-8")
                ss.sendall(m_user_input)

                # use for different selected options
                if selected_option:
                    if selected_option == 'Arrived Flights':
                        m = "1"
                        m = m.encode("utf-8")
                        ss.sendall(m)

                    elif selected_option == 'Delayed flights':
                        m = "2"
                        m = m.encode("utf-8")
                        ss.sendall(m)

                    if selected_option == 'All flights coming from a specific city':
                        m = "3"
                        m = m.encode("utf-8")
                        ss.sendall(m)

                        # Receive acknowledgement from the server (optional)
                        
                        # to enter the city name
                        city_layout = [
                            [sg.Text('Enter the city: '), sg.Input(key='CITY')],
                            [sg.Button('Done')]
                        ]

                        # Create the city_window
                        city_window = sg.Window('Enter City', city_layout, resizable=True)

                        while True:
                            event_city, values_city = city_window.read()
                            if event_city == 'Done':
                                break

                        city_name = values_city['CITY']
                        city_window.close()

                        # Send the entered city name to the server
                        city_name = city_name.encode("utf-8")
                        ss.sendall(city_name)


                    elif selected_option == 'Details of a particular flight':
                        m = "4"
                        m = m.encode("utf-8")
                        ss.sendall(m)

                        # Receive acknowledgement from the server (optional)
                        
                        # Prompt the user to enter the flight number
                        flight_layout = [
                            [sg.Text('Enter the flight number: '), sg.Input(key='flight')],
                            [sg.Button('Done')]
                        ]

                        # Create the flight_window
                        flight_window = sg.Window('Enter flight number', flight_layout, resizable=True)

                        while True:
                            event_flight, values_flight = flight_window.read()
                            if event_flight =='Done':
                                break

                        flight_number = values_flight['flight']
                        flight_window.close()

                        # Send the entered flight number to the server
                        flight_number = flight_number.encode("utf-8")
                        ss.sendall(flight_number)

                else:
                    sg.Popup("Please select an option", title='Option Selection Error')
                    continue

                if event == "OK":
                            # receive from server
                            try:
                                ms = ss.recv(20400).decode("utf-8")
                            except socket.error as e:
                                sg.PopupError(f"Error receiving data from the server: {e}")
                                exit()

                            if ms:
                                sg.PopupScrolled(ms, title='Flight Details')

        except KeyboardInterrupt:
            m = "5"
            m = m.encode("utf-8")
            ss.sendall(m)
            print("Keyboard interrupt detected. Closing the application.")
    # Close the window after the loop
    window.close()

if __name__ == "__main__":
    main()
