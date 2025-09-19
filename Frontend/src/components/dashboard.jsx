import React, {useEffect, useState} from 'react'
import axios from 'axios'
export default function Dashboard({reports, setReports}){
const [msg,setMsg] = useState('')
const [credits, setCredits] = useState(10) // mock credits
const fetchReports = async ()=>{
try{
const res = await axios.get('http://localhost:8000/analyze/reports')
setReports(res.data)
}catch(err){
console.log(err)
}
}
useEffect(()=>{fetchReports()}, [])
const triggerPathway = async ()=>{
// for demo, call webhook with a file_path
await axios.post('http://localhost:8000/pathway/webhook', {file_path: '/path/to/new_policy.pdf'})
setMsg('Pathway update triggered (demo)')
}
return (
<div>
<div className="flex items-center justify-between mb-4">
<div>Credits: <strong>{credits}</strong></div>
<div className="space-x-2">
<button className="px-3 py-1 bg-blue-500 text-white rounded"
onClick={fetchReports}>Refresh Reports</button>
<button className="px-3 py-1 bg-indigo-500 text-white rounded"
onClick={triggerPathway}>Trigger Pathway Update</button>
</div>
</div>
<div>
{reports && reports.length ? (
reports.map(r=> (
<div key={r.report_id} className="mb-3 p-3 border rounded">
<div className="font-semibold">Report {r.report_id}</div>
<div className="text-sm text-gray-600">{r.summary}</div>
</div>
))
) : (
<div className="text-gray-500">No reports yet — upload docs and run
analysis.</div>
)}
</div>
<div className="mt-3 text-sm text-green-600">{msg}</div>
</div>
)
}

