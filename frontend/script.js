async function analyzeResume() {
    const fileInput = document.getElementById("resumeFile");
    const jobDesc = document.getElementById("jobDesc").value;
    const resultDiv = document.getElementById("result");

    if (!fileInput.files.length) {
        alert("Please upload a resume!");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);
    formData.append("job_description", jobDesc);

    resultDiv.innerHTML = "⏳ Analyzing... Please wait...";

    try {
        const response = await fetch("http://127.0.0.1:8000/full-analysis/", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        resultDiv.innerHTML = `
            <h3>📄 File: ${data.filename}</h3>
            <p><strong>Resume Score:</strong> ${data.analysis.resume_score}</p>
            <p><strong>Level:</strong> ${data.analysis.resume_level}</p>
            <p><strong>Detected Skills:</strong> ${data.analysis.detected_skills.join(", ")}</p>
            <p><strong>ATS Match %:</strong> ${data.ats_analysis.match_percentage}%</p>
            <p><strong>Matching Skills:</strong> ${data.ats_analysis.matching_skills.join(", ")}</p>
            <p><strong>Missing Skills:</strong> ${data.ats_analysis.missing_skills.join(", ")}</p>

            <h3>🎯 Interview Questions</h3>
            <ul>
                ${data.analysis.interview_questions.map(q => `<li>${q}</li>`).join("")}
            </ul>
        `;
    } catch (error) {
        resultDiv.innerHTML = "❌ Error connecting to backend!";
    }
}