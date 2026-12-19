import './styles/tokens.css'
import './index.css'
import Hero from './components/Hero'
import DatasetSelector from './components/DatasetSelector'
import PipelineSimulator from './components/PipelineSimulator'
import StreamingChart from './components/StreamingChart'
import ComparisonPanel from './components/ComparisonPanel'
import AblationPanel from './components/AblationPanel'
import Footer from './components/Footer'
import Nav from './components/Nav'
import { useState } from 'react'

export default function App() {
  const [activeDataset, setActiveDataset] = useState('nyc_taxi')
  const [runKey, setRunKey] = useState(0)

  const handleRun = (ds) => {
    setActiveDataset(ds)
    setRunKey(k => k + 1)
  }

  return (
    <div className="layout">
      <Nav />
      <Hero />
      <section id="datasets" style={{ padding: '80px 0 30px' }}>
        <DatasetSelector active={activeDataset} onSelect={handleRun} />
      </section>
      <section id="pipeline" style={{ padding: '20px 0 80px' }}>
        <PipelineSimulator key={runKey} datasetKey={activeDataset} />
      </section>
      <section id="streaming" style={{ padding: '80px 0' }}>
        <StreamingChart activeDataset={activeDataset} />
      </section>
      <section id="comparison" style={{ padding: '80px 0' }}>
        <ComparisonPanel />
      </section>
      <section id="ablation" style={{ padding: '80px 0' }}>
        <AblationPanel />
      </section>
      <Footer />
    </div>
  )
}
