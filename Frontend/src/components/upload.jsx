import React, {useRef, useState} from 'react'
import axios from 'axios'
export default function Upload({onUploaded}){
const ref = useRef()
const [status, setStatus] = useState('')
const handle = async (e) => {
const file = e.target.files[0]
if(!file) return
const form = new FormData()
form.append('file', file)
setStatus('Uploading...')
try{
const res = await axios.post('http://localhost:8000/upload/file', form, {
headers: {'Content-Type': 'multipart/form-data'}
})
setStatus('Uploaded: ' + res.data.filename)
if(onUploaded) onUploaded()
}catch(err){
setStatus('Upload failed')
}
}
return (
<div className="mb-6">
<label className="block mb-2">Upload document (PDF/DOCX/TXT)</label>
<input type="file" ref={ref} onChange={handle} />
<div className="mt-2 text-sm text-gray-600">{status}</div>
</div>
)
}
