import React, {useState} from 'react'
import Upload from './components/Upload'
import Dashboard from './components/Dashboard'
export default function App(){
9
const [reports, setReports] = useState([])
return (
<div className="p-6 font-sans">
<h1 className="text-2xl font-bold mb-4">Smart Doc Checker</h1>
<Upload onUploaded={()=>{/* optionally refresh */}} />
<Dashboard reports={reports} setReports={setReports} />
</div>
)
}
