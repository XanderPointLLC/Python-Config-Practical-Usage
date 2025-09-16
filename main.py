"""This is a demonstration of the common config files types for Python programs"""
import configparser
import json
import yaml

# Global Variables that will load from config file
GLOBAL_VARIABLE = None
INTEGER_EXAMPLE = None

def print_config_vars(store_names_list, store_ip_dict, report_output_path):
    print("Store Names: ", store_names_list)
    print("Store IPs Dictionary: ", store_ip_dict)
    print(store_names_list[0])
    print(store_ip_dict.keys())
    print(store_ip_dict.values())
    print(report_output_path)

def load_config():
    config = configparser.ConfigParser()
    config.read("config.ini")
    global GLOBAL_VARIABLE, INTEGER_EXAMPLE
    GLOBAL_VARIABLE = config["Global Variables"]["ReportOutputPath"]
    INTEGER_EXAMPLE = eval(config["Global Variables"]["IntegerExample"])

def square_integer_example():
    return INTEGER_EXAMPLE * INTEGER_EXAMPLE

def config_ini_test():
    """Easy to read, complex data types like lists and dictionaries get treated as strings."""
    print("Running config ini test...")
    config = configparser.ConfigParser()
    config.read("config.ini")

    # Access values
    store_names_list = eval(config["Store Names"]["StoreNames"])
    store_ip_dict = eval(config["Store IPs Dictionary"]["StoreIPDict"])
    report_output_path = config["Global Variables"]["ReportOutputPath"]

    integer_example = eval(config["Global Variables"]["IntegerExample"])

    integer_squared = integer_example * integer_example

    print(integer_squared)
    # print the imported variables
    print_config_vars(store_names_list, store_ip_dict, report_output_path)
def config_yaml_test():
    """Widely used in Devops, still relatively easy to read."""
    print("Running config yaml test...")

    # Load YAML config
    with open("config.yaml", "r") as f:
        config = yaml.safe_load(f)

    # Access values
    store_names_list = config["StoreNames"]
    store_ip_dict = config["StoreIPDict"]
    report_output_path = config["GlobalVariables"]["ReportOutputPath"]



    # Print the imported variables
    print_config_vars(store_names_list, store_ip_dict, report_output_path)
def config_json_test():
    """Highest Usage Overall (According to stack overflow tags)"""
    print("Running config json test...")

    # Load JSON config
    with open("config.json", "r") as f:
        config = json.load(f)

    # Access values
    store_names_list = config["StoreNames"]
    store_ip_dict = config["StoreIPDict"]
    report_output_path = config["GlobalVariables"]["ReportOutputPath"]

    # Print the imported variables
    print_config_vars(store_names_list, store_ip_dict, report_output_path)

if __name__ == '__main__':
    load_config()
    print(square_integer_example())

