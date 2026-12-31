"""N26 paired controls with new training orders, same frozen inputs."""
import dev_arms as a
import signal
signal.alarm(300)
a.key='N26newOrder'
a.save(a.features())
