from api_rquest import mock_api_call
import psycopg2

def connect_to_db():
    try:
        print("Connecting to database")
        conn = psycopg2.connect(
            host="localhost",
            database="db",
            user="db_user",
            password="db_password",
            port=5000
        )
        return conn


    except psycopg2.Error as e:
        print(f"Error connecting to database: {e}")
        raise

def create_table(conn):
    print("Creating table if not exists")
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE SCHEMA IF NOT EXISTS dev;
            CREATE TABLE IF NOT EXISTS dev.raw_weather_data(
                id SERIAL PRIMARY KEY,
                city TEXT,
                temperature FLOAT,
                weather_description TEXT,
                wind_speed FLOAT,
                timestamp TIMESTAMP,
                insert_date TIMESTAMP DEFAULT NOW(),
                utc_offset TEXT
            );
        """)

        conn.commit()
        print("Table created")
    except psycopg2.Error as e:
        print(f"Error creating table: {e}")
        raise




def insert_weather_data(conn, data):
    try:
        print("Inserting data into table")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO dev.raw_weather_data(city,temperature, weather_description, wind_speed, timestamp,insert_date, utc_offset)
            VALUES (%s, %s, %s, %s, %s, NOW(), %s)
        """,(
            data['location']['name'],
            data['current']['temperature'],
            data['current']['weather_descriptions'][0],
            data['current']['wind_speed'],
            data['location']['localtime'],
            data['location']['utc_offset']
        ))
        conn.commit()
        print("Data inserted")
    except psycopg2.Error as e:
        print(f"Error inserting data: {e}")
        raise

def main():
    try:
        conn = connect_to_db()
        create_table(conn)
        insert_weather_data(conn, mock_api_call())

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        if 'conn' in locals():
            conn.close()
            print("Connection closed")

main()