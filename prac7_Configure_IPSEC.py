class Policy:
    def __init__(self, local_subnet, remote_subnet, mode, pfs, esp):
        self.local_subnet = local_subnet
        self.remote_subnet = remote_subnet
        self.mode = mode
        self.pfs = pfs
        self.esp = esp


class Connection:
    def __init__(self, local_ip, remote_ip):
        self.local_ip = local_ip
        self.remote_ip = remote_ip
        self.policies = []
        self.shared_secret = None

    def add_policy(self, policy):
        self.policies.append(policy)

    def set_psk(self, shared_secret):
        self.shared_secret = shared_secret

    def up(self):
        print("\n--- IPsec Connection Start ---")
        print(f"Local IP: {self.local_ip}")
        print(f"Remote IP: {self.remote_ip}")

        for policy in self.policies:
            print("\nPolicy Details:")
            print(f"  Local Subnet:  {policy.local_subnet}")
            print(f"  Remote Subnet: {policy.remote_subnet}")
            print(f"  Mode:          {policy.mode}")
            print(f"  PFS:           {policy.pfs}")
            print(f"  ESP:           {policy.esp}")

        print(f"\nShared Secret: {self.shared_secret}")
        print("Connection is UP ✅")


# ---------- MAIN CODE ----------
if __name__ == "__main__":
    local_ip = "192.168.1.1"
    remote_ip = "192.168.1.2"
    local_subnet = "10.0.0.0/24"
    remote_subnet = "20.0.0.0/24"
    shared_secret = "india is best"

    conn = Connection(local_ip, remote_ip)

    # Define policies
    inbound_policy = Policy(local_subnet, remote_subnet, mode="tunnel", pfs="group14", esp="aes128-sha256")
    outbound_policy = Policy(remote_subnet, local_subnet, mode="tunnel", pfs="group14", esp="aes128-sha256")

    # Add them to the connection
    conn.add_policy(inbound_policy)
    conn.add_policy(outbound_policy)

    # Set pre-shared key and bring up the connection
    conn.set_psk(shared_secret)
    conn.up()
