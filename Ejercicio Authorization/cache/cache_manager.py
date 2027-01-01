import redis
import json

class CacheManager:
    def __init__(self, host, port, password, *args, **kwargs):
        self.redis_client = redis.Redis(
            host=host,
            port=port,
            password=password,
            *args,
            **kwargs,
        )
        connection_status = self.redis_client.ping()
        if connection_status:
            print("Connection created successfully")


    def store_data(self, key, value, time_to_live=None):
        try:
            if time_to_live is None:
                self.redis_client.set(key, value)
                print(f"Key '{key}' created with value '{value}'.")
            else:
                self.redis_client.setex(key, time_to_live, value)
                print(
                    f"Key '{key}' created with value '{value}' and ttl {time_to_live}."
                )
        except redis.RedisError as error:
            print(f"An error occurred while storing data in Redis: {error}")


    def store_all_data(self, data):
        counter = 1
        for fruit in data:
            self.store_data(f"fruit:{counter}", json.dumps(fruit))
            counter += 1


    def check_key(self, key):
        try:
            key_exists = self.redis_client.exists(key)
            if key_exists:
                print(f"Key '{key}' exists in Redis.")
                ttl = self.redis_client.ttl(key)
                if ttl:
                    print(f"Key '{key}' has a TTL of {ttl}.")
                return True

            print(f"Key '{key}' does not exist in Redis.")
            return False
        except redis.RedisError as error:
            print(f"An error occurred while checking a key in Redis: {error}")
            return False


    def get_data(self, key):
        try:
            output = self.redis_client.get(key)
            if output is not None:
                result = output.decode("utf-8")
                print(f"Value '{result}' found for key '{key}'.")
                return result
            else:
                print(f"No value found for key {key}.")
                return None
        except redis.RedisError as error:
            print(f"An error occurred while retrieving data from Redis: {error}")


    def delete_data(self, key):
        try:
            output = self.redis_client.delete(key)
            if output > 0:
                print(f"Key '{key}' and its value have been deleted.")
            else:
                print(f"Key '{key}' not found.")

            return output == 1
        except redis.RedisError as error:
            print(f"An error occurred while deleting data from Redis: {error}")
            return False


    # def delete_data_with_pattern(self, pattern):
    #     try:
    #         # Iterar sobre las claves que coinciden con el patrón
    #         for key in self.redis_client.scan_iter(match=pattern):
    #             self.delete_data(key)
    #     except redis.RedisError as error:
    #         print(f"An error occurred while deleting data from Redis: {error}")	
    
    
    def get_with_pattern(self, pattern):
        try:
            data = {}
            for key in self.redis_client.scan_iter(match=pattern):
                value = self.get_data(key)
                if value is not None:
                    data[key] = json.loads(value)
            return data
        except redis.RedisError as error:
            print(f"An error occurred while retrieving data from Redis: {error}")