{{- define "mysql.name" -}}
{{- .Chart.Name -}}
{{- end }}

{{- define "mysql.fullname" -}}
{{- .Release.Name }}
{{- end }}

