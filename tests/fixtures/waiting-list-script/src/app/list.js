async function list() {
  const answer = await fetch("/lists");
  return answer.json();
}
