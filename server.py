# created by Nurra Bubshait 202104542 / Zahra Naser 202109513 ---- section 01
 
import socket
import json
import requests
import threading


print('>>>>>> The server is start <<<<<<')
arr_icao = input("Enter the airport code: ")

def info(arr_icao):
    filename = "GA18.json"
    # Define API parameters
    api_params = {
        'access_key': '9a592d1cf864f57b343f7b12109aacc5',
        "icao": arr_icao,
        "limit": 100
    }
    try:
        # Try to open the file for reading (if it not found create new GA18.json)
        with open(filename, "r") as j:
            flight_info = json.load(j) 
        """print(f"Flight information loaded from {filename}")"""

        return flight_info
    
    except FileNotFoundError:
        # make the API request
        api_url = 'http://api.aviationstack.com/v1/flights'
        response = requests.get(api_url, params=api_params)

        if response.status_code == 200:
            flight_info = response.json()
            with open(filename, "w") as j:
                # json.dumps(flight_info, j, indent=3) ---other way to write it
                j.write(json.dumps(flight_info, indent=3))
                
            """print(f"Flight information saved to {filename}")"""
            return flight_info
        else:
            print(f"Error: {response.status_code}")
            print(response.text)
            return None
flight_info = info(arr_icao)

# Function to handle the client's requests
def application(cli, add):
    try:
        # Receive the client's name
        name = cli.recv(2048).decode("utf-8")
        
        print(20 * "-")
        print(f"{name} start the connecting with sever")
        print(20 * "-")
        print()

        while True:
            

            # Receive the client's choice
            send = cli.recv(2048).decode('utf-8')
            m = ""

            if send == "1":
                # Display information for arrived flights
                for flight_data in flight_info['data']:
                    if flight_data['flight_status'] == 'landed':
                        m += f">>>>>>> Flight Information <<<<<<<\n"
                        m += f"Flight IATA code: {flight_data['flight']['iata']}\n"
                        m += f"Departure Airport: {flight_data['departure']['airport']}\n"
                        m += f"Arrival Time: {flight_data['arrival']['actual']}\n"
                        m += f"Arrival Terminal: {flight_data['arrival']['terminal']}\n"
                        m += f"Arrival Gate: {flight_data['arrival']['gate']}\n"
                        m += "\n"

                if not m:
                    m = "No landed flight information available."

                print(" select option (1) ")
                print(f"Client name: {name}")
                print(f"Client address is: ip={add[0]}, port={add[1]}")
                print("selected option : Arrived Flights\n")
                print(20 * "-")
                print()

            elif send == "2":
                # Display information for delayed flights
                for flight_data in flight_info['data']:
                    if (flight_data['arrival']['delay'] != None):
                        m += f">>>>>>> Flight Information <<<<<<<\n"
                        m += f"Flight IATA code: {flight_data['flight']['iata']}\n"
                        m += f"Departure Airport: {flight_data['departure']['airport']}\n"
                        m += f"Original departure Time: {flight_data['departure']['actual']}\n"
                        m += f"Estimated Arrival Time: {flight_data['arrival']['estimated']}\n"
                        m += f"Arrival terminal: {flight_data['arrival']['terminal']}\n"
                        m += f"delay : {flight_data['arrival']['delay']}\n"
                        m += f"Arrival Gate: {flight_data['arrival']['gate']}\n"
                        m += "\n"

                if not m:
                    m = "No delayed flight information available."
                
                print(" select option (2) ")
                print(f"Client name: {name}")
                print(f"Client address is: ip={add[0]}, port={add[1]}")
                print("selected option : Delayed flights\n")
                print(20 * "-")
                print()

            elif send == "3":
                # Receive the city name from the client
                city_name = cli.recv(2048).decode('utf-8')
                city_name = city_name.upper()
                # Display information for all flights coming from a specific city
                for flight_data in flight_info['data']:
                    if flight_data['departure']['iata'] == city_name :
                        m += f">>>>>>> Flight Information <<<<<<<\n"
                        m += f"Flight IATA code: {flight_data['flight']['iata']}\n"
                        m += f"Departure Airport: {flight_data['departure']['airport']}\n"
                        m += f"Original departure Time: {flight_data['departure']['actual']}\n"
                        m += f"Estimated Arrival Time: {flight_data['arrival']['estimated']}\n"
                        m += f"Arrival Gate: {flight_data['arrival']['gate']}\n"
                        m += f"Departure Gate: {flight_data['departure']['gate']}\n"
                        m += f"flight status: {flight_data['flight_status']}\n"
                        m += "\n"

                if not m:
                    m = "No flight information available."
                print(" select option (3) ")
                print(f"Client name: {name}")
                print(f"{name} entered the city : {city_name}")
                print(f"Client address is: ip={add[0]}, port={add[1]}")
                print("selected option : All flights comming from a spicific city\n")
                print(20*"-")
                print()

            elif send == "4":

                # Receive the flight number from the client
                flight_number = cli.recv(2048).decode('utf-8')
                
                # Display detailed information for a particular flight
                for flight_data in flight_info['data']:
                    if flight_data['flight']['iata'] == flight_number :
                        m += f">>>>>>> Flight Information <<<<<<<\n"
                        m += f"Flight IATA code: {flight_data['flight']['iata']}\n"
                        m += f"Departure Airport: {flight_data['departure']['airport']}\n"
                        m += f"Departure Gate: {flight_data['departure']['gate']}\n"
                        m += f"Departure terminal: {flight_data['departure']['terminal']}\n"
                        m += f"Arrival airport: {flight_data['arrival']['airport']}\n"
                        m += f"Arrival Gate: {flight_data['arrival']['gate']}\n"
                        m += f"Arrival terminal: {flight_data['arrival']['terminal']}\n"
                        m += f"flight_status: {flight_data['flight_status']}\n"
                        m += f"schaduled Departure time: {flight_data['departure']['scheduled']}\n"
                        m += f"scheduled arrival time: {flight_data['arrival']['scheduled']}\n"
                        m += "\n"

                if not m:
                    m = "No flight information available."
                
                print(" select option (4) ")
                print(f"Client name: {name}")
                print(f"Client {name} entered the flight number: {flight_number}")
                print(f"Client address is: ip={add[0]}, port={add[1]}")
                print("selected option : Details of a particular flight\n")
                print(20*"-")
                print()

            #if user exit (close connection)
            elif send == "5":
                cli.close()
                break
            
            cli.sendall(m.encode('utf-8'))

    except ConnectionResetError:
        print(f"Connection with {name} forcibly closed by the remote host.")
    
    finally:
        cli.close()
        print(f"{name} disconnected")
        print(20 * "-")
        print()

# TCP server connection 
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as ss:
    IP = "127.0.0.1"
    PORT = 4012
    ss.bind((IP, PORT))
    ss.listen(3)
    thread = []

    # Accept incoming connections and handle each client
    while True:
        try: 
            cli, add = ss.accept()
            t = threading.Thread(target=application, args=(cli, add))
            thread.append(t)
            t.start()
        except: 
            print("Error, shutting down server")
            ss.close()
            exit()
