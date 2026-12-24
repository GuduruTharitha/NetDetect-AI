# NetDetect AI - Intelligent Troubleshooting Engine

FAULT_GUIDE = {
    "Normal Network": {
        "severity": "Low",
        "description": "Measurements match a normal network profile.",
        "causes": [
            "No major fault indicated by the provided measurements."
        ],
        "solutions": [
            "Continue monitoring network performance.",
            "Repeat the tests if connectivity problems occur.",
            "Keep network software and drivers updated."
        ]
    },

    "High Latency": {
        "severity": "Moderate",
        "description": "Network communication may be experiencing delays.",
        "causes": [
            "Long network routing paths.",
            "Weak wireless signal.",
            "High network traffic.",
            "Slow response from the remote server."
        ],
        "solutions": [
            "Move closer to the Wi-Fi router.",
            "Pause unnecessary background downloads.",
            "Try a wired Ethernet connection.",
            "Repeat latency tests using different destinations."
        ]
    },

    "Packet Loss": {
        "severity": "High",
        "description": "Some network packets may not reach their destination.",
        "causes": [
            "Wireless interference.",
            "Unstable network connection.",
            "Faulty network cables.",
            "Overloaded network equipment."
        ],
        "solutions": [
            "Check network cables and Wi-Fi signal strength.",
            "Reconnect to the network.",
            "Compare ICMP and TCP connectivity results.",
            "Contact the network administrator if the issue persists."
        ]
    },

    "DNS Failure": {
        "severity": "High",
        "description": "The network may have difficulty resolving domain names.",
        "causes": [
            "Unavailable DNS server.",
            "Incorrect DNS configuration.",
            "Temporary DNS service interruption.",
            "Network connectivity problems."
        ],
        "solutions": [
            "Check whether other websites are accessible.",
            "Repeat DNS resolution tests.",
            "Check the configured DNS settings.",
            "Contact the network administrator if resolution fails."
        ]
    },

    "Network Congestion": {
        "severity": "Moderate",
        "description": "Network demand may be exceeding available capacity.",
        "causes": [
            "Too many devices using the network.",
            "Heavy downloads or streaming.",
            "Insufficient available bandwidth.",
            "High background network activity."
        ],
        "solutions": [
            "Pause unnecessary downloads and streaming.",
            "Check bandwidth usage.",
            "Reduce unnecessary network traffic.",
            "Retry network tests during less busy periods.",
            "Try a wired Ethernet connection."
        ]
    }
}


def get_troubleshooting(prediction):

    return FAULT_GUIDE.get(
        prediction,
        {
            "severity": "Unknown",
            "description": "Insufficient information for diagnosis.",
            "causes": ["The network condition could not be classified."],
            "solutions": [
                "Collect additional network measurements.",
                "Repeat connectivity tests."
            ]
        }
    )


# Test the troubleshooting engine

if __name__ == "__main__":

    print("=" * 60)
    print("NETDETECT AI - TROUBLESHOOTING ENGINE")
    print("=" * 60)

    for fault in FAULT_GUIDE:

        result = get_troubleshooting(fault)

        print("\nNetwork Status:", fault)
        print("Severity:", result["severity"])
        print("Description:", result["description"])

        print("\nPossible Causes:")

        for cause in result["causes"]:
            print("-", cause)

        print("\nRecommended Actions:")

        for index, solution in enumerate(result["solutions"], 1):
            print(f"{index}. {solution}")

        print("-" * 60)

    print("\nTroubleshooting engine tested successfully!")