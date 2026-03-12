# STARLINK ZABBIX

from argparse import ArgumentParser
from json import dumps
import starlink_grpc as star

ap = ArgumentParser(prog="starlink-zabbix")
ap.add_argument('--host', default="192.168.100.1", help="host ip")
ap.add_argument('--port', default="9200", help="host port")

args = ap.parse_args()

def main():
    try:
        context = star.ChannelContext(target=f"{args.host}:{args.port}")
        status = star.status_data(context)

        response = {}
        for key in status[0]:
            response[key] = status[0][key]
        for key in status[2]:
            response[key] = status[2][key]

        print(dumps(response))
    except Exception:
        print(dumps({}))


if __name__ == "__main__":
    main()