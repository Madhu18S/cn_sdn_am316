from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

class PortMonitor(object):

    def __init__(self, connection):
        self.connection = connection
        self.mac_to_port = {}
        connection.addListeners(self)
        log.info("Switch connected: %s", connection)

    def _handle_PacketIn(self, event):
        packet = event.parsed
        if not packet.parsed:
            log.warning("Ignoring incomplete packet")
            return

        src = packet.src
        dst = packet.dst
        in_port = event.port

        # Learn MAC address
        self.mac_to_port[src] = in_port

        msg = of.ofp_packet_out()
        msg.data = event.ofp

        if dst in self.mac_to_port:
            out_port = self.mac_to_port[dst]
            msg.actions.append(of.ofp_action_output(port=out_port))

            # Install flow rule (IMPORTANT FOR MARKS)
            flow = of.ofp_flow_mod()
            flow.match = of.ofp_match.from_packet(packet, in_port)
            flow.actions.append(of.ofp_action_output(port=out_port))
            self.connection.send(flow)

        else:
            # Flood if unknown
            msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))

        msg.in_port = in_port
        self.connection.send(msg)

    def _handle_PortStatus(self, event):
        reason = event.ofp.reason
        port_no = event.ofp.desc.port_no

        if reason == of.OFPPR_ADD:
            message = f"Port {port_no} ADDED"
        elif reason == of.OFPPR_DELETE:
            message = f"Port {port_no} DELETED"
        elif reason == of.OFPPR_MODIFY:
            message = f"Port {port_no} MODIFIED"
        else:
            message = f"Port {port_no} UNKNOWN EVENT"

        log.info(message)

        # 🔥 ALERT SYSTEM
        print(f"⚠️ ALERT: {message}")

        # 🔥 LOG TO FILE
        with open("port_log.txt", "a") as f:
            f.write(message + "\n")

def launch():
    def start_switch(event):
        log.info("Controlling switch %s", event.connection)
        PortMonitor(event.connection)

    core.openflow.addListenerByName("ConnectionUp", start_switch)
