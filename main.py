import csv
import operator
import logging as log
import time


class Problem(object):
    def __init__(self, req_file, vlan_file, output=[], output_file="csv/output.csv"):
        self.req_file = req_file  # requests.csv file
        self.vlan_file = vlan_file  # vlans.csv file
        self.output = output  # original output data_list, Initialize empty list
        self.output_file = output_file  # output.csv file

    def fetch_request_data(self, filename):
        """
            Reading CSV files.
            converting str to int.
            returning int rows data
            :param filename: "requests.csv" or "vlans.csv"
            :return: rows
        """
        rows = []  # Initialize empty list
        try:
            with open(filename, 'r') as f:
                csv_reader = csv.reader(f, delimiter=',')
                header = next(csv_reader)
                rows = [list(map(int, row)) for row in
                        csv_reader]  # converting CVS string data in to integer by mapping
            f.close()
        except Exception as e:
            log.error("Error in read mode of file `%s`: `%s`" % (filename, e))
        return rows

    def write_output_file(self):
        try:
            with open(self.output_file, "w") as f:
                writer = csv.writer(f)
                self.output.insert(0, ["request_id", "device_id", "primary_port", "vlan_id"])
                writer.writerows(self.output)
            f.close()
        except Exception as e:
            log.error("Error in write mode of file `%s``" % (e))

    def perform_vlan_sort(self):
        """:return: sorted_vlan list
        """
        sorted_vlan = []  # Initialize empty list for sorted Vlans
        "Calling fetch_request_data function with returning int rows data "
        rows = self.fetch_request_data(self.vlan_file)
        try:
            sorted_vlan = sorted(rows, key=operator.itemgetter(2))  # Sorting rows data
        except Exception as e:
            log.error("Something went wrong in sorting file `%s`: `%s`" % (self.vlan_file, e))
        return sorted_vlan

    def operation(self, req_id, redudant, v_rows):
        try:
            for i, val in enumerate(v_rows):  # for loop that iterates over the vlans row integer data
                device_id, port, vlan_id = val  # first row in sorted vlans data
                next_val = v_rows[i + 1]
                next_device_id, next_port, next_vlan_id = v_rows[i + 1]  # very next row in sorted vlans row data
                port_list = sorted([port, next_port])

                if redudant == 1 and (device_id == next_device_id) and port_list == [0, 1]:
                    """if request is redundant, and device_id and next device id same 
                        with different port extending output list with out_data"""
                    out_data = sorted([[req_id] + val, [req_id] + next_val], key=lambda x: x[2])
                    self.output.extend(out_data)
                    return v_rows[i + 1:]  # returning vlans row data by excluding two row that met if condition
                elif redudant == 0 and port == 1:
                    """if request is not redundant, and primary port
                        extending output list with out_data"""
                    self.output.append([req_id] + val)
                    return v_rows[i:]  # returning vlans row data by excluding one row that met if condition
                else:
                    pass
        except Exception as e:
            log.error("Something went wrong `%s`" % (e))
        return v_rows

    def execute(self, r_rows, v_rows):
        # for loop that iterates over the request row integer data
        for data in r_rows:
            req_id, redudant = data  # request id and redundancy
            v_rows = self.operation(req_id, redudant, v_rows)  # request id, redundancy and list of valns passing.
        return True

    def start(self):
        """
        main method
        """
        start_time = time.time()
        r_rows = self.fetch_request_data(self.req_file)  # requests row int data
        v_rows = self.perform_vlan_sort()  # vlans sorted int data
        self.execute(r_rows, v_rows)  # passing request and vlans data into the execute function
        self.write_output_file()  # writing output.csv file
        print("Took %s seconds to generate output.csv file." % (time.time() - start_time))


if __name__ == '__main__':
    obj = Problem("csv/requests.csv", "csv/vlans.csv")
    obj.start()
