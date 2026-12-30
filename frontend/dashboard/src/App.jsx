import { useEffect, useRef, useState } from 'react'
import './App.css'

const API = 'http://127.0.0.1:8003'

function App() {
  const [metrics, setMetrics] = useState(null)
  const [blockerData, setBlockerData] = useState(null)
  const [monitorStatus, setMonitorStatus] = useState(null)
  const [loading, setLoading] = useState(true)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const [liveConnection, setLiveConnection] = useState('Connecting')
  const [liveProfilerPid, setLiveProfilerPid] = useState(null)
  const [liveSampleCount, setLiveSampleCount] = useState(0)
  const [liveUpdatedAt, setLiveUpdatedAt] = useState('')

  const flamegraphFrameRef = useRef(null)
  const latestFlamegraphRef = useRef(null)

  async function fetchDashboard() {
    try {
      const [metricsResponse, blockersResponse, statusResponse] =
        await Promise.all([
          fetch(`${API}/system/metrics`),
          fetch(`${API}/blockers`),
          fetch(`${API}/monitor/status`),
        ])

      if (!metricsResponse.ok || !blockersResponse.ok || !statusResponse.ok) {
        throw new Error('One or more backend endpoints returned an error.')
      }

      const [metricsData, blockersData, statusData] = await Promise.all([
        metricsResponse.json(),
        blockersResponse.json(),
        statusResponse.json(),
      ])

      setMetrics(metricsData)
      setBlockerData(blockersData)
      setMonitorStatus(statusData)
      setError('')
    } catch (err) {
      setError(`Backend connection failed: ${err.message}`)
    } finally {
      setLoading(false)
    }
  }

  async function controlMonitoring(action) {
    setBusy(true)
    setError('')

    try {
      const response = await fetch(`${API}/monitor/${action}`, {
        method: 'POST',
      })

      if (!response.ok) {
        throw new Error(`Could not ${action} monitoring.`)
      }

      await response.json()
      await fetchDashboard()
    } catch (err) {
      setError(err.message)
    } finally {
      setBusy(false)
    }
  }

  function sendLatestSnapshot() {
    const snapshot = latestFlamegraphRef.current
    const frame = flamegraphFrameRef.current

    if (!snapshot || !frame?.contentWindow) {
      return
    }

    frame.contentWindow.postMessage(
      {
        type: 'tachyonpulse-flamegraph',
        data: snapshot,
      },
      window.location.origin
    )
  }

  useEffect(() => {
    let socket = null
    let reconnectTimer = null
    let stopped = false

    function connectWebSocket() {
      if (stopped) return

      setLiveConnection('Connecting')
      socket = new WebSocket('ws://127.0.0.1:8003/ws/flamegraph')

      socket.onopen = () => {
        setLiveConnection('Connected')
      }

      socket.onmessage = (event) => {
        try {
          const message = JSON.parse(event.data)

          if (message.type !== 'flamegraph_snapshot') return

          const profilerData = message.data

          if (!profilerData?.available || !profilerData.flamegraph) {
            latestFlamegraphRef.current = null
            setLiveProfilerPid(null)
            setLiveSampleCount(
              typeof message.status?.samples === 'number'
                ? message.status.samples
                : 0
            )
            setLiveUpdatedAt(new Date().toLocaleTimeString())
            return
          }

          const snapshot = profilerData.flamegraph
          latestFlamegraphRef.current = snapshot

          setLiveProfilerPid(profilerData.pid)

          // Display the actual live profiler sample count.
          // Flamegraph snapshot.value remains dedicated to visualization.
          setLiveSampleCount(
            typeof message.status?.samples === 'number'
              ? message.status.samples
              : 0
          )

          setLiveUpdatedAt(new Date().toLocaleTimeString())

          sendLatestSnapshot()
        } catch (err) {
          console.error('Invalid flamegraph WebSocket message:', err)
        }
      }

      socket.onclose = () => {
        if (stopped) return

        setLiveConnection('Disconnected')
        reconnectTimer = setTimeout(connectWebSocket, 2000)
      }

      socket.onerror = () => {
        socket.close()
      }
    }

    connectWebSocket()

    return () => {
      stopped = true
      clearTimeout(reconnectTimer)

      if (socket) socket.close()
    }
  }, [])

  useEffect(() => {
    fetchDashboard()

    const interval = setInterval(fetchDashboard, 2000)

    return () => clearInterval(interval)
  }, [])

  const blockers = blockerData?.blockers || []

  const latestBlocker = blockers.length
    ? blockers[blockers.length - 1]
    : null

  return (
    <main className="dashboard">

      <header className="topbar">
        <div>
          <div className="brand">
            TACHYON<span>PULSE</span>
          </div>
          <p className="subtitle">
            Python Performance Monitoring System
          </p>
        </div>

        <div className="connection">
          <span
            className={`status-dot ${
              monitorStatus?.running ? 'active' : ''
            }`}
          />
          {monitorStatus?.running
            ? 'Monitoring Active'
            : 'Monitoring Inactive'}
        </div>
      </header>

      <section className="welcome">
        <div>
          <p className="eyebrow">SYSTEM OVERVIEW</p>
          <h1>Performance Dashboard</h1>
          <p className="description">
            Real-time system metrics and event-loop blocker detection.
          </p>
        </div>

        <div className="controls">
          <button
            className="start-button"
            onClick={() => controlMonitoring('start')}
            disabled={busy || monitorStatus?.running}
          >
            Start Monitoring
          </button>

          <button
            className="stop-button"
            onClick={() => controlMonitoring('stop')}
            disabled={busy || !monitorStatus?.running}
          >
            Stop Monitoring
          </button>
        </div>
      </section>

      {error && (
        <div className="error-banner">{error}</div>
      )}

      {loading && !metrics ? (
        <div className="loading">
          Connecting to TachyonPulse backend...
        </div>
      ) : (
        <>
          <section className="metrics-grid">

            <article className="metric-card">
              <p className="card-label">CPU USAGE</p>

              <div className="metric-value">
                {metrics
                  ? `${metrics.cpu_usage_percent.toFixed(1)}%`
                  : '--'}
              </div>

              <div className="progress-track">
                <div
                  className="progress-fill cpu-fill"
                  style={{
                    width: `${metrics?.cpu_usage_percent || 0}%`,
                  }}
                />
              </div>

              <p className="card-note">
                Processor utilization
              </p>
            </article>

            <article className="metric-card">
              <p className="card-label">RAM USAGE</p>

              <div className="metric-value">
                {metrics
                  ? `${metrics.ram_usage_percent.toFixed(1)}%`
                  : '--'}
              </div>

              <div className="progress-track">
                <div
                  className="progress-fill ram-fill"
                  style={{
                    width: `${metrics?.ram_usage_percent || 0}%`,
                  }}
                />
              </div>

              <p className="card-note">
                {metrics
                  ? `${metrics.available_ram_mb.toLocaleString()} MB available of ${metrics.total_ram_mb.toLocaleString()} MB`
                  : 'Memory utilization'}
              </p>
            </article>

            <article className="metric-card">
              <p className="card-label">TOTAL BLOCKERS</p>

              <div className="metric-value">
                {blockerData?.total_blockers ?? '--'}
              </div>

              <p className="card-note">
                Detected event-loop delays
              </p>
            </article>

            <article className="metric-card">
              <p className="card-label">LATEST BLOCKER DELAY</p>

              <div className="metric-value">
                {latestBlocker
                  ? `${latestBlocker.delay_ms} ms`
                  : '--'}
              </div>

              <p className="card-note">
                Detection threshold: {blockerData?.threshold_ms ?? '--'} ms
              </p>
            </article>

          </section>

          <section className="panel">
            <div className="panel-heading">
              <div>
                <p className="eyebrow">SYS.MONITORING</p>
                <h2>Blocker Detection Status</h2>
              </div>

              <span
                className={`status-pill ${
                  monitorStatus?.monitoring_active
                    ? 'pill-active'
                    : ''
                }`}
              >
                {monitorStatus?.monitoring_active
                  ? 'ENGINE ACTIVE'
                  : 'ENGINE INACTIVE'}
              </span>
            </div>

            <div className="status-grid">
              <div>
                <span>Monitoring</span>
                <strong>
                  {monitorStatus?.running ? 'Running' : 'Stopped'}
                </strong>
              </div>

              <div>
                <span>Threshold</span>
                <strong>
                  {monitorStatus?.threshold_ms ?? '--'} ms
                </strong>
              </div>

              <div>
                <span>sys.monitoring</span>
                <strong>
                  {monitorStatus?.monitoring_available
                    ? 'Available'
                    : 'Unavailable'}
                </strong>
              </div>

              <div>
                <span>Detection engine</span>
                <strong>
                  {monitorStatus?.monitoring_active
                    ? 'Active'
                    : 'Inactive'}
                </strong>
              </div>
            </div>
          </section>

          <section className="panel">
            <div className="panel-heading">
              <div>
                <p className="eyebrow">LIVE DIAGNOSTICS</p>
                <h2>Recent Blocker Events</h2>
              </div>

              <span className="event-count">
                {blockers.length} events
              </span>
            </div>

            {blockers.length === 0 ? (
              <p className="empty-state">
                No blocker events detected yet.
              </p>
            ) : (
              <div className="table-wrapper">
                <table>
                  <thead>
                    <tr>
                      <th>Timestamp</th>
                      <th>Delay</th>
                      <th>Threshold</th>
                      <th>Function</th>
                      <th>Operation</th>
                    </tr>
                  </thead>

                  <tbody>
                    {[...blockers].reverse().map((blocker, index) => (
                      <tr key={`${blocker.timestamp}-${index}`}>
                        <td>
                          {new Date(
                            blocker.timestamp
                          ).toLocaleTimeString()}
                        </td>

                        <td className="delay-cell">
                          {blocker.delay_ms} ms
                        </td>

                        <td>
                          {blocker.threshold_ms} ms
                        </td>

                        <td>
                          {blocker.attribution?.function ||
                            'Not attributed'}
                        </td>

                        <td>
                          {blocker.attribution?.operation || '--'}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </section>

          {/* D3 FLAMEGRAPH SECTION */}

          <section className="panel flamegraph-panel">
            <div className="panel-heading">
              <div>
                <p className="eyebrow">
                  PROFILING VISUALIZATION
                </p>
                <h2>Async Flamegraph</h2>
              </div>

              <span className="event-count">
                WebSocket: {liveConnection}
                {' · '}PID: {liveProfilerPid ?? '--'}
                {' · '}Samples: {liveSampleCount.toLocaleString()}
                {' · '}Updated: {liveUpdatedAt || '--'}
              </span>
            </div>

            <iframe
              ref={flamegraphFrameRef}
              title="Async profiling flamegraph"
              src="/async-flamegraph.html"
              className="flamegraph-frame"
              loading="lazy"
              onLoad={sendLatestSnapshot}
            />
          </section>

        </>
      )}

      <footer>
        TACHYONPULSE · Python Performance Monitoring & Profiling System
        <span>Dashboard refresh: 2 seconds</span>
      </footer>

    </main>
  )
}

export default App